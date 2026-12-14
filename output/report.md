# Apple BI - report as of 2026-12-14

Active valid listings: **6271**, days of data: **13** (2026-11-30 - 2026-12-14)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 12668 | 8754 | 1489 | 97 | 39 | 30 | 671 | 154 | 320 | 18 | 795 | 301 | 69 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1641 | 691 | 104 | 4 | 1 | 6 | 25 | 7 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a hand-labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5564 | 87 % | 100 % | 45 % | 42 % |
| Hyperinzerce.cz | 16 | 75 % | 56 % | 38 % | 88 % |
| Inzerko.cz | 691 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 196 | 6 000 (181) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro | 128 | 159 | 13 400 (155) | 13 000 (1) | 13 900 (3) | 7 % |
| iPhone 15 Pro Max | 256 | 155 | 15 000 (141) | - | 15 250 (14) | 2 % |
| iPhone 17 Pro Max | 256 | 146 | 25 999 (141) | - | 26 500 (5) | 2 % |
| iPhone 16 Pro Max | 256 | 143 | 18 999 (133) | - | 20 725 (10) | 9 % |
| iPhone 14 Pro | 128 | 139 | 10 000 (128) | - | 11 000 (11) | 10 % |
| iPhone 15 | 128 | 139 | 11 000 (134) | - | 10 500 (5) | 5 % |
| iPhone 16 Pro | 128 | 137 | 16 500 (135) | - | 15 000 (2) | 10 % |
| iPhone 14 | 128 | 127 | 7 900 (118) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 112 | 19 990 (109) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 17 Pro | 256 | 112 | 24 500 (106) | - | 27 500 (6) | 12 % |
| iPhone 18 Pro | 256 | 107 | 31 500 (106) | - | 33 500 (1) | 6 % |
| iPhone 16 Pro | 256 | 107 | 18 000 (102) | - | 19 299 (5) | 7 % |
| iPhone 15 Pro | 256 | 100 | 14 500 (92) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 97 | 2 500 (77) | - | 4 500 (20) | 80 % |
| iPhone 13 Pro | 128 | 88 | 8 500 (81) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 87 | 14 990 (83) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 76 | 10 000 (73) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 76 | 6 500 (71) | - | 6 500 (5) | 0 % |
| iPhone 11 | 64 | 72 | 3 000 (60) | - | 2 500 (12) | 20 % |
| iPhone 12 | 64 | 69 | 4 000 (62) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 18 Pro Max | 256 | 66 | 34 990 (66) | - | - | - |
| iPhone 14 Pro Max | 128 | 58 | 10 999 (55) | - | 13 000 (3) | 18 % |
| iPhone SE 2 | 64 | 53 | 2 100 (52) | - | 2 190 (1) | 4 % |
| iPhone 12 mini | 64 | 47 | 4 000 (46) | - | 5 500 (1) | 38 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 417 | 24 490 |
| 2024 | 2 | 579 | 17 499 |
| 2023 | 3 | 703 | 13 500 |
| 2022 | 4 | 570 | 9 500 |
| 2021 | 5 | 581 | 7 000 |
| 2020 | 6 | 434 | 4 200 |
| 2019 | 7 | 209 | 3 500 |
| 2018 | 8 | 96 | 2 500 |
| 2017 | 9 | 29 | 3 100 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 196 | +6 % |
| new | 124 | +9 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2058 | 100 |
| Jihomoravský | 813 | 100 |
| Moravskoslezský | 636 | 102 |
| Středočeský | 512 | 97 |
| Jihočeský | 268 | 102 |
| Ústecký | 250 | 97 |
| Plzeňský | 196 | 101 |
| Královéhradecký | 194 | 100 |
| Olomoucký | 177 | 104 |
| Zlínský | 170 | 100 |
| Pardubický | 145 | 100 |
| Liberecký | 128 | 94 |
| Vysočina | 99 | 97 |
| Karlovarský | 69 | 96 |
| Neznámý | 29 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro | 256 | Bazoš.cz | Praha | 1 000 | 31 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/225170179/iphone-18-pro-256gb-burgundsky-cervena.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 990 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 500 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 500 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 500 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Královéhradecký | 1 490 | 11 750 | 13 % | [link](https://pc.bazos.cz/inzerat/227308555/ipad-mini-4-128gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 11 750 | 13 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 500 | 11 750 | 13 % | [link](https://pc.bazos.cz/inzerat/227609890/apple-ipad-mini-4.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 64 | Bazoš.cz | Praha | 1 000 | 7 499 | 13 % | [link](https://mobil.bazos.cz/inzerat/227507241/apple-ipad-air-64-gb-a1474-krasny-stav-baterie-91.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 2 990 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| iPad (9. gen) | 4 | 8.0 |
| Apple Watch Series 11 | 4 | 9.5 |
| iPhone 14 Plus | 20 | 10.4 |
| iPhone 17 | 114 | 11.1 |
| iPhone 16 Pro Max | 208 | 11.4 |
| iPhone 17 Pro | 147 | 11.4 |
| iPhone 15 Plus | 20 | 11.8 |
| iPhone 15 | 136 | 12.2 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 18 Pro | 152 | 13.0 |
| iPhone 13 | 179 | 13.2 |
| iPhone 16 Pro | 250 | 14.0 |
| iPhone 7 Plus | 5 | 14.2 |
| iPhone 18 Pro Max | 79 | 14.4 |
| iPhone 15 Pro | 186 | 14.4 |
| iPhone 17 Air | 7 | 14.6 |
| iPhone 13 mini | 55 | 14.7 |
| iPhone 17 Pro Max | 190 | 14.7 |
| iPhone 15 Pro Max | 113 | 14.8 |
| iPhone 12 Pro | 38 | 15.7 |
| Apple Watch Series 10 | 14 | 15.9 |
| iPhone 16e | 29 | 16.1 |
| iPhone 16 Plus | 28 | 16.4 |
| iPad | 5 | 17.0 |
| iPhone 12 mini | 53 | 17.1 |
| AirPods Pro | 8 | 17.1 |
| iPhone 12 Pro Max | 29 | 17.6 |
| iPhone XR | 35 | 17.6 |
| iPhone 12 | 85 | 17.7 |
| iPhone 14 | 108 | 17.8 |
| iPhone SE 3 | 22 | 18.2 |
| iPhone 16 | 74 | 18.6 |
| iPhone 13 Pro Max | 42 | 18.8 |
| iPhone 17e | 14 | 20.1 |
| iPad Air | 11 | 20.3 |
| iPhone SE 2 | 58 | 20.5 |
| iPad Pro 11 | 8 | 20.9 |
| iPhone 11 | 76 | 20.9 |
| iPhone 14 Pro Max | 63 | 20.9 |
| iPhone 14 Pro | 122 | 21.6 |
| iPad (11. gen) | 10 | 21.9 |
| iPhone 13 Pro | 118 | 22.0 |
| iPad Mini | 9 | 22.0 |
| iPhone 11 Pro | 22 | 22.2 |
| iPhone XS Max | 7 | 23.4 |
| AirPods Max | 4 | 23.8 |
| Apple Watch Ultra 1 | 4 | 23.8 |
| iPhone 11 Pro Max | 10 | 24.2 |
| Apple Watch Series 9 | 3 | 24.7 |
| iPhone SE | 9 | 26.8 |
| iPhone XS | 7 | 28.0 |
| Apple Watch SE | 20 | 28.4 |
| iPad Pro 12.9 | 5 | 29.0 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone 7 | 17 | 30.4 |
| iPhone X | 15 | 31.5 |
| Apple Watch Series 7 | 3 | 32.0 |
| Apple Watch | 35 | 33.9 |
| iPhone 6 | 7 | 34.9 |
| iPhone 8 | 20 | 36.2 |
| iPad (7. gen) | 5 | 41.2 |
| AirPods Pro 2 | 6 | 44.3 |
| Apple Watch Ultra 2 | 3 | 45.0 |
