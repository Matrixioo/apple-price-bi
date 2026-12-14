# Apple BI - report as of 2026-12-14

Active valid listings: **5756**, days of data: **12** (2026-11-30 - 2026-12-13)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 12186 | 7312 | 1455 | 95 | 38 | 73 | 1099 | 136 | 313 | 17 | 1308 | 340 | 60 % |
| Hyperinzerce.cz | 30 | 14 | 3 | 0 | 0 | 0 | 2 | 4 | 3 | 0 | 3 | 1 | 47 % |
| Inzerko.cz | 1634 | 694 | 101 | 4 | 1 | 9 | 20 | 7 | 715 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a hand-labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5050 | 85 % | 100 % | 42 % | 35 % |
| Hyperinzerce.cz | 12 | 83 % | 58 % | 33 % | 75 % |
| Inzerko.cz | 694 | 48 % | 99 % | 0 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 188 | 6 000 (173) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro | 128 | 152 | 13 445 (148) | 13 500 (1) | 13 900 (3) | 3 % |
| iPhone 15 Pro Max | 256 | 142 | 15 000 (129) | - | 15 500 (13) | 3 % |
| iPhone 17 Pro Max | 256 | 142 | 25 999 (137) | - | 26 500 (5) | 2 % |
| iPhone 16 Pro Max | 256 | 136 | 18 999 (126) | - | 20 725 (10) | 9 % |
| iPhone 15 | 128 | 134 | 11 000 (129) | - | 10 500 (5) | 5 % |
| iPhone 16 Pro | 128 | 131 | 16 500 (129) | - | 15 000 (2) | 10 % |
| iPhone 14 Pro | 128 | 131 | 10 000 (120) | - | 11 000 (11) | 10 % |
| iPhone 14 | 128 | 122 | 7 900 (113) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 Pro | 256 | 106 | 24 000 (100) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 101 | 19 990 (98) | 8 200 (1) | 25 750 (2) | 214 % |
| Apple Watch | ? | 101 | 2 300 (81) | - | 4 500 (20) | 96 % |
| iPhone 16 Pro | 256 | 97 | 18 250 (92) | - | 19 299 (5) | 6 % |
| iPhone 15 Pro | 256 | 87 | 14 500 (79) | - | 16 500 (8) | 14 % |
| iPhone 13 Pro | 128 | 85 | 8 500 (78) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 73 | 14 990 (69) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 13 mini | 128 | 69 | 6 500 (64) | - | 6 500 (5) | 0 % |
| iPhone 12 | 64 | 67 | 3 995 (60) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 11 | 64 | 65 | 3 000 (53) | - | 2 500 (12) | 20 % |
| iPhone 14 Pro | 256 | 61 | 9 990 (58) | - | 15 000 (3) | 50 % |
| iPhone 14 Pro Max | 128 | 55 | 10 994 (52) | - | 13 000 (3) | 18 % |
| iPhone 12 Pro | 128 | 48 | 5 500 (39) | - | 6 500 (9) | 18 % |
| iPhone 12 | 128 | 47 | 4 499 (43) | - | 4 000 (4) | 12 % |
| iPhone 12 mini | 64 | 45 | 4 100 (44) | - | 5 500 (1) | 34 % |
| iPhone 13 Pro Max | 128 | 44 | 9 390 (39) | - | 9 990 (5) | 6 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 377 | 24 500 |
| 2024 | 2 | 526 | 17 500 |
| 2023 | 3 | 636 | 13 500 |
| 2022 | 4 | 516 | 9 500 |
| 2021 | 5 | 537 | 7 000 |
| 2020 | 6 | 388 | 4 494 |
| 2019 | 7 | 192 | 3 500 |
| 2018 | 8 | 90 | 2 500 |
| 2017 | 9 | 24 | 3 700 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 160 | +11 % |
| new | 148 | +8 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1888 | 100 |
| Jihomoravský | 752 | 100 |
| Moravskoslezský | 521 | 101 |
| Středočeský | 456 | 97 |
| Jihočeský | 279 | 100 |
| Ústecký | 235 | 98 |
| Plzeňský | 207 | 100 |
| Královéhradecký | 172 | 100 |
| Olomoucký | 161 | 105 |
| Zlínský | 145 | 100 |
| Pardubický | 133 | 100 |
| Liberecký | 131 | 96 |
| Karlovarský | 59 | 97 |
| Vysočina | 38 | 95 |
| Neznámý | 25 | 90 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Praha | 1 000 | 15 250 | 7 % | [link](https://mobil.bazos.cz/inzerat/227616124/klec-smallrig-pro-iphone-15-pro-max.php) |
| iPhone 15 Pro | ? | Bazoš.cz | Praha | 800 | 11 750 | 7 % | [link](https://mobil.bazos.cz/inzerat/225788180/original-apple-pink-pro-iphone-15-pro-silikonove.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 999 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 13 990 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Plzeňský | 1 120 | 15 250 | 7 % | [link](https://mobil.bazos.cz/inzerat/227628319/novy-displej-iphone-15-pro-max.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Plzeňský | 1 280 | 15 250 | 8 % | [link](https://mobil.bazos.cz/inzerat/225529634/novy-displej-pro-apple-iphone-15-pro-max.php) |
| iPhone 16 | ? | Bazoš.cz | Plzeňský | 1 250 | 14 500 | 9 % | [link](https://mobil.bazos.cz/inzerat/225549416/novy-displej-pro-iphone-16.php) |
| iPhone 15 | ? | Bazoš.cz | Plzeňský | 950 | 10 500 | 9 % | [link](https://mobil.bazos.cz/inzerat/225492319/novy-displej-pro-iphone-15.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro | ? | Bazoš.cz | Plzeňský | 1 100 | 11 750 | 9 % | [link](https://mobil.bazos.cz/inzerat/227628324/novy-displej-iphone-15-pro.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Plzeňský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225395130/novy-displej-pro-iphone-14-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 250 | 10 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 15 Pro | ? | Bazoš.cz | Plzeňský | 1 200 | 11 750 | 10 % | [link](https://mobil.bazos.cz/inzerat/225529632/novy-displej-pro-apple-iphone-15-pro.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 | ? | Bazoš.cz | Plzeňský | 1 100 | 10 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225529635/novy-displej-pro-apple-iphone-15.php) |
| iPhone 17 Pro | ? | Bazoš.cz | Praha | 2 290 | 21 550 | 11 % | [link](https://mobil.bazos.cz/inzerat/225649482/displej-pro-iphone-17-pro-originalni-repasovany.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 13 990 | 11 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 13 990 | 11 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| iPhone 14 Plus | 17 | 8.6 |
| Apple Watch Series 11 | 3 | 8.7 |
| AirPods Max | 3 | 11.3 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 12 Pro | 29 | 12.9 |
| iPhone 16e | 21 | 13.1 |
| iPhone 17 Pro | 107 | 13.9 |
| iPhone 17 Air | 6 | 14.3 |
| iPhone 13 | 143 | 14.7 |
| iPhone 15 | 89 | 14.7 |
| iPhone 15 Pro | 143 | 14.9 |
| iPhone 15 Plus | 16 | 15.1 |
| iPhone 17 Pro Max | 161 | 15.3 |
| iPhone 12 mini | 41 | 15.3 |
| iPhone 17 | 71 | 15.4 |
| iPhone 12 | 69 | 15.5 |
| iPhone 7 Plus | 4 | 16.0 |
| iPhone 16 Pro Max | 119 | 16.3 |
| iPhone 13 mini | 40 | 16.4 |
| iPhone XR | 28 | 16.4 |
| iPhone 16 Pro | 171 | 16.6 |
| iPhone SE | 14 | 16.8 |
| iPad Pro 11 | 6 | 17.2 |
| Apple Watch Series 10 | 12 | 18.0 |
| iPhone 12 Pro Max | 28 | 18.1 |
| iPhone 16 Plus | 22 | 18.3 |
| iPhone 15 Pro Max | 85 | 18.4 |
| iPhone 14 | 92 | 19.8 |
| iPhone 13 Pro Max | 35 | 20.0 |
| iPhone 14 Pro Max | 54 | 20.1 |
| iPad Air | 11 | 20.3 |
| iPhone 16 | 55 | 20.9 |
| iPhone 17e | 9 | 21.4 |
| iPhone 14 Pro | 94 | 21.6 |
| iPad Mini | 9 | 22.0 |
| iPhone 11 | 64 | 22.1 |
| iPhone 11 Pro Max | 8 | 22.5 |
| iPhone 13 Pro | 91 | 22.6 |
| iPhone SE 3 | 14 | 22.6 |
| iPhone XS Max | 7 | 23.4 |
| iPhone SE 2 | 42 | 23.7 |
| Apple Watch Ultra 1 | 4 | 23.8 |
| AirPods Pro | 5 | 24.4 |
| iPhone 11 Pro | 15 | 24.5 |
| iPhone 6 | 4 | 26.0 |
| iPad (7. gen) | 3 | 28.0 |
| Apple Watch SE | 17 | 29.2 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone X | 14 | 29.4 |
| iPhone XS | 6 | 29.8 |
| iPad | 14 | 30.0 |
| Apple Watch Series 7 | 3 | 32.0 |
| iPhone 7 | 15 | 32.9 |
| iPad Pro 12.9 | 4 | 33.0 |
| Apple Watch | 36 | 34.9 |
| iPhone 8 | 19 | 34.9 |
| AirPods | 5 | 37.6 |
| Apple Watch Ultra 2 | 3 | 45.0 |
| AirPods Pro 2 | 5 | 47.6 |
