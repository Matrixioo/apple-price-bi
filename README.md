# apple-price-bi

A small BI project I built to compare prices of used Apple devices on Czech classifieds sites (Bazos.cz, Hyperinzerce.cz and Inzerko.cz).

The idea: if you buy and resell used iPhones or MacBooks, where should you buy, what price should you ask, and how fast do models lose value?

Live charts (updated every day): https://matrixioo.github.io/apple-price-bi/

## How it works

1. Scrapers collect Apple listings from the three sites once a day and save the raw data to `data/raw/` (one small file per day).
2. The ETL step cleans the listing titles. For example "iPhone 15 Pro BATERIE 100% TOP" becomes model iPhone 15 Pro, 128 GB, like new, battery 100 %. It also throws out accessories, broken phones, "buying" posts and replicas.
3. The data is loaded into a SQLite warehouse with a star schema. The fact table stores one row per listing per day, so you can see price changes and how long a listing stays online (a rough proxy for how fast it sells).
4. `analysis.py` writes a KPI report to `output/report.md` and `charts.py` builds an interactive page with price charts.

A GitHub Actions workflow runs all of this every day and publishes the charts to GitHub Pages.

## Some early findings

- A used iPhone loses roughly a quarter of its value per year. The median price is about 25 500 CZK for last year's models, 18 500 CZK for 2-year-old ones and 6 500 CZK for 5-year-old ones.
- Bazos is usually a bit cheaper than Inzerko for the same iPhone.
- Listings priced way below the median are almost always scams or broken devices.

## How accurate is it

Listing titles are messy, so I checked how often the pipeline gets them wrong. I took random listings, labelled them with the help of AI and compared them with what the pipeline produced.

I used two samples. The first one (168 listings) was for finding mistakes and fixing the rules. The second one (140 different listings) was labelled only after the fixes, so it shows the real accuracy on new data:

- 94 % of listings are correctly kept or thrown out (84 % before the fixes)
- 92 % of real sales make it into the analysis (76 % before)
- model 92 %, storage 100 %, price 100 %, region 97 %
- condition is the weakest field at about 85 %, because "like new" vs "used" is written in free text and is partly a judgement call

Details and every error are in `output/quality.md`. To check it yourself: `python quality.py evaluate --set test`.

## Running it

```
pip install -r requirements.txt
python run.py          # collect today's data (about 20 minutes)
python rebuild.py      # rebuild the warehouse from data/raw/
python analysis.py     # KPI report
python charts.py       # charts page
```

`python export_powerbi.py` exports the tables to CSV for Power BI, and `docs/powerbi_guide.md` describes the data model and suggested DAX measures.

## Notes

- The scrapers respect robots.txt and wait 2 seconds between requests. Sbazar.cz is not included because its robots.txt blocks crawlers, and Facebook Marketplace needs a login.
- Seller names are not stored. Phone numbers and emails that sellers write into the listing text are masked.
- Prices are asking prices, not real sale prices.

Built with Python, SQLite and SQL.
