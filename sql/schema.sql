-- =====================================================================
--  Apple BI - data warehouse (SQLite), star schema
--
--  stg_listing           - staging: raw data of every run (the E in ETL)
--  dim_*                 - dimensions
--  fact_listing_snapshot - fact: "listing X cost P on day D"
--                          (grain = 1 listing x 1 day of observation)
-- =====================================================================

-- ---------- technical tables ----------
CREATE TABLE IF NOT EXISTS etl_run (
    run_id              INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at          TEXT NOT NULL,
    finished_at         TEXT,
    n_raw               INTEGER,
    n_valid             INTEGER,
    complete_categories TEXT          -- categories crawled to the last page
);

CREATE TABLE IF NOT EXISTS stg_listing (
    run_id        INTEGER NOT NULL REFERENCES etl_run(run_id),
    source        TEXT NOT NULL,
    external_id   TEXT NOT NULL,
    url           TEXT,
    title         TEXT,
    description   TEXT,
    price_text    TEXT,
    location      TEXT,
    postal_code   TEXT,
    posted_date   TEXT,
    views         INTEGER,
    category_hint TEXT,
    is_top        INTEGER,
    scraped_at    TEXT NOT NULL
);

-- ---------- dimensions ----------
CREATE TABLE IF NOT EXISTS dim_marketplace (
    marketplace_key INTEGER PRIMARY KEY,
    code            TEXT UNIQUE NOT NULL,
    name            TEXT NOT NULL,
    url             TEXT
);
INSERT OR IGNORE INTO dim_marketplace VALUES
    (1, 'bazos',        'Bazoš.cz',        'https://www.bazos.cz'),
    (2, 'hyperinzerce', 'Hyperinzerce.cz', 'https://hyperinzerce.cz'),
    (3, 'inzerko',      'Inzerko.cz',      'https://inzerko.cz');

CREATE TABLE IF NOT EXISTS dim_date (
    date_key   INTEGER PRIMARY KEY,   -- YYYYMMDD
    date       TEXT UNIQUE NOT NULL,
    year       INTEGER, quarter INTEGER, month INTEGER, month_name TEXT,
    iso_week   INTEGER, day INTEGER, weekday INTEGER, weekday_name TEXT, is_weekend INTEGER
);

CREATE TABLE IF NOT EXISTS dim_region (
    region_key  INTEGER PRIMARY KEY AUTOINCREMENT,
    region_name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_key   INTEGER PRIMARY KEY AUTOINCREMENT,
    family        TEXT NOT NULL,              -- iPhone / iPad / MacBook / ...
    model         TEXT NOT NULL,              -- 'iPhone 15 Pro'
    storage_gb    INTEGER NOT NULL DEFAULT 0, -- 0 = not stated in the listing
    release_year  INTEGER,                    -- from reference_products.csv
    new_price_czk INTEGER,                    -- price of a new device (Apple.cz / Alza)
    UNIQUE (family, model, storage_gb)
);

CREATE TABLE IF NOT EXISTS dim_condition (
    condition_key INTEGER PRIMARY KEY,
    code          TEXT UNIQUE NOT NULL,
    name          TEXT NOT NULL
);
INSERT OR IGNORE INTO dim_condition VALUES
    (1, 'new', 'New / sealed'),
    (2, 'like_new', 'Like new'),
    (3, 'used', 'Used');

-- The listing as an entity (slowly changing dimension): first/last seen,
-- whether it is still active, and why it was rejected.
CREATE TABLE IF NOT EXISTS dim_listing (
    listing_key     INTEGER PRIMARY KEY AUTOINCREMENT,
    marketplace_key INTEGER NOT NULL REFERENCES dim_marketplace(marketplace_key),
    external_id     TEXT NOT NULL,
    url             TEXT,
    title           TEXT,
    category_hint   TEXT,
    posted_date     TEXT,
    first_seen      TEXT NOT NULL,
    last_seen       TEXT NOT NULL,
    is_active       INTEGER NOT NULL DEFAULT 1,
    ended_date      TEXT,             -- day the listing disappeared (~ sold / withdrawn)
    chip            TEXT,
    battery_pct     INTEGER,
    is_valid        INTEGER NOT NULL,
    invalid_reason  TEXT,
    UNIQUE (marketplace_key, external_id)
);
CREATE INDEX IF NOT EXISTS ix_listing_seen ON dim_listing(marketplace_key, last_seen);

-- ---------- fact ----------
CREATE TABLE IF NOT EXISTS fact_listing_snapshot (
    date_key        INTEGER NOT NULL REFERENCES dim_date(date_key),
    listing_key     INTEGER NOT NULL REFERENCES dim_listing(listing_key),
    product_key     INTEGER NOT NULL REFERENCES dim_product(product_key),
    marketplace_key INTEGER NOT NULL REFERENCES dim_marketplace(marketplace_key),
    region_key      INTEGER NOT NULL REFERENCES dim_region(region_key),
    condition_key   INTEGER NOT NULL REFERENCES dim_condition(condition_key),
    price_czk       INTEGER NOT NULL,
    views           INTEGER,
    is_top          INTEGER,
    PRIMARY KEY (date_key, listing_key)
);
CREATE INDEX IF NOT EXISTS ix_fact_product ON fact_listing_snapshot(product_key);
CREATE INDEX IF NOT EXISTS ix_fact_mp      ON fact_listing_snapshot(marketplace_key);

-- ---------- analytical views ----------
DROP VIEW IF EXISTS v_listing_current;
-- Listings seen in the last crawl of their marketplace, with the latest price.
-- is_active alone is not enough: outside fully crawled categories a listing is never marked as ended.
CREATE VIEW v_listing_current AS
SELECT l.listing_key, m.name AS marketplace, p.family, p.model, p.storage_gb,
       c.code AS condition, r.region_name AS region, f.price_czk, f.views, f.is_top,
       l.battery_pct, l.first_seen, l.url, p.new_price_czk, p.release_year,
       ROUND(100.0 * f.price_czk / p.new_price_czk, 1) AS pct_of_new_price
FROM dim_listing l
JOIN fact_listing_snapshot f ON f.listing_key = l.listing_key
 AND f.date_key = (SELECT MAX(date_key) FROM fact_listing_snapshot x WHERE x.listing_key = l.listing_key)
JOIN dim_marketplace m ON m.marketplace_key = f.marketplace_key
JOIN dim_product p     ON p.product_key     = f.product_key
JOIN dim_condition c   ON c.condition_key   = f.condition_key
JOIN dim_region r      ON r.region_key      = f.region_key
WHERE l.is_active = 1 AND l.is_valid = 1
  AND l.last_seen = (SELECT MAX(x.last_seen) FROM dim_listing x WHERE x.marketplace_key = l.marketplace_key);

DROP VIEW IF EXISTS v_listing_lifetime;
CREATE VIEW v_listing_lifetime AS         -- how many days a listing was online (proxy for time to sell)
SELECT l.listing_key, m.name AS marketplace, p.family, p.model, p.storage_gb,
       MIN(f.price_czk) AS min_price, MAX(f.price_czk) AS max_price,
       MAX(f.price_czk) - MIN(f.price_czk) AS price_drop,
       l.first_seen, l.ended_date,
       julianday(l.ended_date) - julianday(COALESCE(l.posted_date, l.first_seen)) AS days_listed
FROM dim_listing l
JOIN fact_listing_snapshot f ON f.listing_key = l.listing_key
JOIN dim_marketplace m ON m.marketplace_key = l.marketplace_key
JOIN dim_product p ON p.product_key = f.product_key
WHERE l.is_active = 0 AND l.is_valid = 1
GROUP BY l.listing_key;

DROP VIEW IF EXISTS v_data_quality;
CREATE VIEW v_data_quality AS             -- how many records were rejected and why (data quality)
SELECT m.name AS marketplace, COALESCE(l.invalid_reason, 'OK') AS status, COUNT(*) AS n
FROM dim_listing l JOIN dim_marketplace m ON m.marketplace_key = l.marketplace_key
GROUP BY 1, 2;
