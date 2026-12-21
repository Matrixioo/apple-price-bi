# Apple BI - report as of 2026-12-21

Active valid listings: **5309**, days of data: **19** (2026-11-30 - 2026-12-21)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 15655 | 10914 | 1722 | 114 | 49 | 36 | 842 | 198 | 389 | 19 | 1012 | 360 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1654 | 701 | 105 | 4 | 1 | 7 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4622 | 87 % | 100 % | 50 % | 44 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 92 % |
| Inzerko.cz | 674 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 191 | 6 000 (176) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro | 128 | 169 | 13 000 (166) | - | 13 900 (3) | 7 % |
| iPhone 15 Pro Max | 256 | 159 | 15 000 (146) | - | 15 500 (13) | 3 % |
| iPhone 16 Pro Max | 256 | 149 | 18 945 (138) | - | 20 700 (11) | 9 % |
| iPhone 17 Pro Max | 256 | 148 | 25 945 (142) | - | 26 500 (6) | 2 % |
| iPhone 14 Pro | 128 | 144 | 10 000 (132) | - | 10 500 (12) | 5 % |
| iPhone 15 | 128 | 138 | 11 000 (134) | - | 10 845 (4) | 1 % |
| iPhone 16 Pro | 128 | 126 | 16 495 (124) | - | 15 000 (2) | 10 % |
| iPhone 16 Pro | 256 | 123 | 18 000 (118) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 119 | 24 000 (113) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 110 | 19 500 (107) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 14 | 128 | 109 | 7 900 (100) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 18 Pro | 256 | 107 | 31 000 (106) | - | 33 500 (1) | 8 % |
| iPhone 15 Pro | 256 | 105 | 14 490 (97) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 93 | 2 999 (73) | - | 4 500 (20) | 50 % |
| iPhone 13 Pro | 128 | 90 | 8 490 (83) | 8 300 (1) | 9 500 (6) | 14 % |
| iPhone 16 | 128 | 84 | 14 900 (81) | - | 17 000 (3) | 14 % |
| iPhone 14 Pro | 256 | 72 | 9 999 (69) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 70 | 6 799 (65) | - | 6 500 (5) | 5 % |
| iPhone 11 | 64 | 65 | 3 000 (55) | - | 2 700 (10) | 11 % |
| iPhone 18 Pro Max | 256 | 57 | 34 500 (57) | - | - | - |
| iPhone 12 | 64 | 57 | 3 950 (50) | 4 500 (1) | 4 250 (6) | 14 % |
| iPhone 14 Pro Max | 128 | 54 | 11 000 (51) | - | 13 000 (3) | 18 % |
| iPhone 12 mini | 64 | 54 | 4 000 (53) | - | 5 500 (1) | 38 % |
| iPhone SE 2 | 64 | 51 | 2 150 (50) | - | 2 190 (1) | 2 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 435 | 24 000 |
| 2024 | 2 | 585 | 17 490 |
| 2023 | 3 | 729 | 13 498 |
| 2022 | 4 | 566 | 9 500 |
| 2021 | 5 | 552 | 7 000 |
| 2020 | 6 | 404 | 4 497 |
| 2019 | 7 | 201 | 3 500 |
| 2018 | 8 | 92 | 2 500 |
| 2017 | 9 | 31 | 3 100 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 159 | +8 % |
| new | 93 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1686 | 100 |
| Jihomoravský | 690 | 100 |
| Moravskoslezský | 529 | 104 |
| Středočeský | 448 | 97 |
| Jihočeský | 240 | 104 |
| Ústecký | 221 | 95 |
| Plzeňský | 169 | 100 |
| Olomoucký | 166 | 107 |
| Královéhradecký | 148 | 100 |
| Zlínský | 144 | 100 |
| Pardubický | 137 | 98 |
| Liberecký | 120 | 97 |
| Vysočina | 96 | 99 |
| Karlovarský | 49 | 100 |
| Neznámý | 26 | 89 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 999 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 700 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 999 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 999 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 745 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 594 | 12 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 150 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 150 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 14 999 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 14 999 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 000 | 14 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |
| Apple Watch SE | ? | Bazoš.cz | Pardubický | 450 | 3 100 | 15 % | [link](https://mobil.bazos.cz/inzerat/225839624/apple-watch-se-gps-44-poskozene-na-nd.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 4 | 7.2 |
| Apple Watch Series 11 | 5 | 8.6 |
| Apple Watch Ultra 4 | 3 | 8.7 |
| iPhone 14 Plus | 28 | 10.0 |
| Apple Watch Ultra 3 | 19 | 10.3 |
| iPhone 15 Plus | 25 | 10.8 |
| iPhone 17 Air | 11 | 10.9 |
| iPhone 16 Pro Max | 306 | 11.5 |
| iPhone 17 Pro | 228 | 12.1 |
| iPhone 17 | 181 | 12.8 |
| iPhone 18 Pro | 224 | 13.4 |
| iPhone 16 Pro | 384 | 13.6 |
| iPhone 15 | 184 | 13.6 |
| iPhone 16e | 41 | 13.9 |
| iPhone 17 Pro Max | 304 | 13.9 |
| iPhone 13 | 301 | 14.1 |
| iPhone 15 Pro Max | 177 | 14.7 |
| iPhone 16 Plus | 43 | 15.2 |
| iPhone XR | 56 | 15.2 |
| iPhone 12 Pro | 66 | 16.1 |
| Apple Watch Series 10 | 23 | 16.3 |
| iPhone 13 mini | 99 | 16.5 |
| iPhone 12 | 139 | 16.6 |
| iPhone 16 | 130 | 16.6 |
| iPhone 12 Pro Max | 38 | 16.7 |
| iPhone 18 Pro Max | 137 | 16.7 |
| iPhone 17e | 24 | 16.8 |
| iPhone 15 Pro | 293 | 16.9 |
| iPhone 14 | 166 | 17.7 |
| Apple Watch Series 9 | 5 | 17.8 |
| iPad Mini | 13 | 17.9 |
| iPhone 14 Pro Max | 104 | 18.5 |
| iPad | 10 | 18.6 |
| iPad Air | 29 | 18.7 |
| iPhone SE 2 | 93 | 18.7 |
| iPad (11. gen) | 16 | 19.0 |
| iPhone 14 Pro | 200 | 19.0 |
| iPad (10. gen) | 5 | 19.2 |
| iPhone 12 mini | 79 | 19.2 |
| iPad (9. gen) | 10 | 19.3 |
| iPhone 11 | 120 | 20.6 |
| AirPods Pro | 11 | 20.9 |
| AirPods Max | 5 | 21.0 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone SE 3 | 28 | 21.5 |
| iPad Pro | 3 | 21.7 |
| iPhone XS Max | 10 | 22.3 |
| iPhone 13 Pro Max | 62 | 22.6 |
| iPhone 13 Pro | 167 | 22.6 |
| iPad Pro 11 | 10 | 22.7 |
| iPhone SE | 13 | 22.8 |
| iPhone 11 Pro | 32 | 23.2 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 7 | 5 | 23.4 |
| iPhone 11 Pro Max | 13 | 23.9 |
| Apple Watch SE | 29 | 27.3 |
| iPhone 8 Plus | 6 | 28.7 |
| Apple Watch | 54 | 29.6 |
| iPhone X | 19 | 30.3 |
| iPhone 6 | 9 | 30.9 |
| iPad (7. gen) | 7 | 31.3 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPhone XS | 20 | 32.7 |
| iPhone 8 | 34 | 32.7 |
| Apple Watch Ultra 2 | 9 | 33.3 |
| iPhone 7 | 27 | 33.5 |
| iPad Pro 12.9 | 6 | 34.2 |
| Apple Watch Series 8 | 5 | 41.6 |
| Apple Watch Ultra | 6 | 44.3 |
| AirPods Pro 2 | 8 | 44.6 |
| iPhone 5 | 3 | 46.7 |
| AirPods 4 | 3 | 50.3 |
