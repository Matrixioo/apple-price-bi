# Power BI dashboard: step by step

## 1. Load the data
1. `python export_powerbi.py` writes CSV files to `output/powerbi/`.
2. Power BI Desktop -> **Get Data -> Text/CSV**: load `fact_listing_snapshot` and all `dim_*` tables.
   **Folder** also works, but then the tables have to be split by hand, so loading the CSV files one by one is simpler.
3. **Model view**: many-to-one relationships, single-direction filtering:

| fact_listing_snapshot | Dimension |
|---|---|
| date_key | dim_date.date_key |
| product_key | dim_product.product_key |
| marketplace_key | dim_marketplace.marketplace_key |
| region_key | dim_region.region_key |
| condition_key | dim_condition.condition_key |
| listing_key | dim_listing.listing_key |

4. Mark `dim_date` as a date table (**Mark as date table**, column `date`).

## 2. DAX measures

```DAX
Listings = DISTINCTCOUNT ( fact_listing_snapshot[listing_key] )

Median Price = MEDIAN ( fact_listing_snapshot[price_czk] )

Avg Price = AVERAGE ( fact_listing_snapshot[price_czk] )

-- Price on the last observed day (so listings are not counted once per day)
Current Median Price =
VAR LastDay = MAX ( dim_date[date_key] )
RETURN CALCULATE ( [Median Price], dim_date[date_key] = LastDay )

-- Median of the same model and storage across all marketplaces and regions
Config Median =
CALCULATE ( [Median Price],
    REMOVEFILTERS ( dim_marketplace ), REMOVEFILTERS ( dim_region ), REMOVEFILTERS ( dim_condition ) )

-- Price index: < 100 = cheaper than the market
Price Index = DIVIDE ( [Median Price], [Config Median] ) * 100

-- Share of the new-device price (requires new_price_czk in reference_products.csv)
Pct of New Price =
DIVIDE ( [Median Price], AVERAGE ( dim_product[new_price_czk] ) )

-- Model age
Model Age (years) = YEAR ( TODAY () ) - AVERAGE ( dim_product[release_year] )

-- Liquidity: average lifetime of ended listings
Avg Days Listed =
AVERAGEX (
    FILTER ( dim_listing, dim_listing[is_active] = 0 && NOT ISBLANK ( dim_listing[ended_date] ) ),
    DATEDIFF ( COALESCE ( dim_listing[posted_date], dim_listing[first_seen] ), dim_listing[ended_date], DAY ) )

-- Share of rejected records (data quality)
Invalid Share =
DIVIDE ( CALCULATE ( COUNTROWS ( dim_listing ), dim_listing[is_valid] = 0 ), COUNTROWS ( dim_listing ) )
```

> If `dim_listing[posted_date]` and `ended_date` are loaded as text, change their type to **Date** in Power Query.

## 3. Dashboard pages

**Page 1. Market overview**
- KPI cards: Listings, Current Median Price, Invalid Share, number of marketplaces.
- Bar chart: number of listings by `family`.
- Donut chart: share of each marketplace.
- Slicers: family, model, storage_gb, condition.

**Page 2. Marketplace comparison** *(the main page for business question 1)*
- Matrix: rows `model` + `storage_gb`, columns `marketplace`, values Median Price, with color-scale conditional formatting.
- Bar chart of Price Index by marketplace: where it is cheapest to buy.

**Page 3. Regions**
- Filled map by `region_name` (append ", Czechia") showing Price Index.
- Table: region, Listings, Price Index.

**Page 4. Depreciation**
- Scatter chart: X = Model Age, Y = Pct of New Price (or Median Price), size = Listings.
- Line chart of Median Price over `dim_date[date]` for the selected model (dynamics).

**Page 5. Pricing for sellers** *(business question 2)*
- Slicers: model, storage_gb, condition.
- Cards: Config Median plus the 25th and 75th percentiles:
  `P25 = PERCENTILE.INC ( fact_listing_snapshot[price_czk], 0.25 )`
- Histogram of the price distribution.
- Table of "deals" priced below 80 % of Config Median, with links (`dim_listing[url]`, Data category = Web URL).

**Page 6. Liquidity and data quality**
- Bar chart of Avg Days Listed by model: what sells the fastest.
- Table `v_data_quality`: how many records were rejected and why.
