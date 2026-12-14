# Apple BI - report as of 2026-12-14

Active valid listings: **6235**, days of data: **12** (2026-11-30 - 2026-12-13)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 12186 | 8395 | 1460 | 95 | 38 | 25 | 635 | 150 | 311 | 17 | 762 | 298 | 69 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1634 | 687 | 104 | 4 | 1 | 6 | 25 | 7 | 717 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a hand-labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5532 | 87 % | 100 % | 45 % | 42 % |
| Hyperinzerce.cz | 16 | 75 % | 56 % | 38 % | 88 % |
| Inzerko.cz | 687 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 198 | 6 000 (183) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro | 128 | 160 | 13 490 (156) | 13 500 (1) | 13 900 (3) | 3 % |
| iPhone 16 Pro Max | 256 | 150 | 18 999 (140) | - | 20 725 (10) | 9 % |
| iPhone 15 Pro Max | 256 | 148 | 15 000 (135) | - | 15 500 (13) | 3 % |
| iPhone 17 Pro Max | 256 | 146 | 25 999 (141) | - | 26 500 (5) | 2 % |
| iPhone 15 | 128 | 140 | 11 000 (135) | - | 10 500 (5) | 5 % |
| iPhone 14 Pro | 128 | 138 | 10 000 (127) | - | 11 000 (11) | 10 % |
| iPhone 16 Pro | 128 | 137 | 16 500 (135) | - | 15 000 (2) | 10 % |
| iPhone 14 | 128 | 129 | 7 900 (120) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 112 | 19 990 (109) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 17 Pro | 256 | 111 | 24 490 (105) | - | 27 500 (6) | 12 % |
| iPhone 18 Pro | 256 | 105 | 31 490 (104) | - | 33 500 (1) | 6 % |
| iPhone 16 Pro | 256 | 105 | 18 290 (100) | - | 19 299 (5) | 6 % |
| iPhone 15 Pro | 256 | 101 | 14 500 (93) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 96 | 2 500 (76) | - | 4 500 (20) | 80 % |
| iPhone 13 Pro | 128 | 89 | 8 500 (82) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 85 | 14 990 (81) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 13 mini | 128 | 76 | 6 390 (71) | - | 6 500 (5) | 2 % |
| iPhone 18 Pro Max | 256 | 75 | 34 990 (75) | - | - | - |
| iPhone 11 | 64 | 70 | 3 000 (58) | - | 2 500 (12) | 20 % |
| iPhone 14 Pro | 256 | 69 | 9 994 (66) | - | 15 000 (3) | 50 % |
| iPhone 12 | 64 | 69 | 4 000 (62) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 14 Pro Max | 128 | 59 | 11 000 (56) | - | 13 000 (3) | 18 % |
| iPhone 12 | 128 | 50 | 4 450 (45) | 4 450 (1) | 4 000 (4) | 11 % |
| iPhone 12 Pro | 128 | 50 | 5 500 (41) | - | 6 500 (9) | 18 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 414 | 24 495 |
| 2024 | 2 | 579 | 17 500 |
| 2023 | 3 | 690 | 13 500 |
| 2022 | 4 | 565 | 9 499 |
| 2021 | 5 | 590 | 7 000 |
| 2020 | 6 | 433 | 4 200 |
| 2019 | 7 | 209 | 3 500 |
| 2018 | 8 | 97 | 2 500 |
| 2017 | 9 | 28 | 3 300 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 189 | +6 % |
| new | 122 | +10 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2052 | 100 |
| Jihomoravský | 803 | 100 |
| Moravskoslezský | 622 | 102 |
| Středočeský | 490 | 97 |
| Jihočeský | 272 | 102 |
| Ústecký | 248 | 98 |
| Královéhradecký | 202 | 100 |
| Plzeňský | 194 | 101 |
| Olomoucký | 176 | 104 |
| Zlínský | 166 | 100 |
| Pardubický | 148 | 100 |
| Liberecký | 131 | 94 |
| Vysočina | 103 | 97 |
| Karlovarský | 69 | 97 |
| Neznámý | 29 | 90 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro | 256 | Bazoš.cz | Praha | 1 000 | 31 490 | 3 % | [link](https://mobil.bazos.cz/inzerat/225170179/iphone-18-pro-256gb-burgundsky-cervena.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 800 | 16 000 | 5 % | [link](https://mobil.bazos.cz/inzerat/226987257/mobilfox-pro-shock-20-sklo-prisavka-iphone-15-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 990 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Královéhradecký | 2 000 | 34 990 | 6 % | [link](https://mobil.bazos.cz/inzerat/226298450/rezervace-iphone-18-pro-max-256-burghundy.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 245 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 700 | 9 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 245 | 11 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 245 | 11 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 2 945 | 14 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 2 945 | 14 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Air | 64 | Bazoš.cz | Praha | 1 000 | 7 250 | 14 % | [link](https://mobil.bazos.cz/inzerat/227507241/apple-ipad-air-64-gb-a1474-krasny-stav-baterie-91.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| iPhone 14 Plus | 17 | 8.6 |
| Apple Watch Series 11 | 3 | 8.7 |
| iPhone 16 Pro Max | 188 | 11.5 |
| iPhone 16e | 25 | 11.6 |
| iPhone 17 Pro | 135 | 11.7 |
| iPhone 17 | 102 | 11.7 |
| iPhone 15 | 126 | 11.8 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 15 Plus | 17 | 13.2 |
| iPhone 18 Pro | 144 | 13.3 |
| iPhone 16 Pro | 230 | 13.4 |
| iPhone 15 Pro | 170 | 13.4 |
| iPhone 12 Pro | 32 | 13.5 |
| iPhone 13 | 157 | 14.0 |
| iPhone 7 Plus | 5 | 14.2 |
| iPhone 17 Pro Max | 173 | 14.5 |
| iPhone 17 Air | 6 | 14.8 |
| iPhone 13 mini | 47 | 15.1 |
| iPhone 15 Pro Max | 102 | 15.1 |
| iPhone 18 Pro Max | 67 | 15.1 |
| iPhone 12 | 72 | 15.2 |
| iPhone 12 mini | 44 | 15.3 |
| iPhone 16 Plus | 27 | 16.5 |
| iPad | 5 | 17.0 |
| iPhone XR | 32 | 17.0 |
| iPad Pro 11 | 6 | 17.2 |
| Apple Watch Series 10 | 12 | 18.0 |
| iPhone 13 Pro Max | 37 | 18.0 |
| iPhone 12 Pro Max | 28 | 18.1 |
| iPhone 17e | 12 | 18.5 |
| iPhone 14 | 96 | 18.8 |
| iPhone 16 | 64 | 18.8 |
| iPhone SE 3 | 20 | 19.6 |
| iPhone 14 Pro Max | 60 | 19.8 |
| iPad Air | 11 | 20.3 |
| iPhone 14 Pro | 109 | 20.6 |
| iPhone SE 2 | 53 | 20.9 |
| iPhone 13 Pro | 99 | 21.1 |
| iPhone 11 | 69 | 21.4 |
| iPad Mini | 9 | 22.0 |
| iPhone 11 Pro Max | 8 | 22.5 |
| iPhone 11 Pro | 17 | 22.8 |
| iPhone XS Max | 7 | 23.4 |
| AirPods Max | 4 | 23.8 |
| Apple Watch Ultra 1 | 4 | 23.8 |
| iPad (11. gen) | 9 | 24.1 |
| AirPods Pro | 5 | 24.4 |
| iPhone SE | 6 | 26.2 |
| iPhone XS | 7 | 28.0 |
| Apple Watch SE | 17 | 29.2 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone X | 14 | 29.4 |
| iPhone 6 | 6 | 30.5 |
| Apple Watch Series 7 | 3 | 32.0 |
| iPhone 7 | 16 | 32.0 |
| iPad Pro 12.9 | 4 | 33.0 |
| Apple Watch | 34 | 33.3 |
| iPhone 8 | 19 | 34.9 |
| iPad (7. gen) | 5 | 41.2 |
| Apple Watch Ultra 2 | 3 | 45.0 |
| AirPods Pro 2 | 5 | 47.6 |
