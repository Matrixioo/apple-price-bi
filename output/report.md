# Apple BI - report as of 2026-12-16

Active valid listings: **6531**, days of data: **14** (2026-11-30 - 2026-12-16)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 13468 | 9315 | 1569 | 101 | 41 | 33 | 718 | 164 | 338 | 18 | 851 | 320 | 69 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1645 | 694 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a hand-labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5821 | 87 % | 100 % | 44 % | 42 % |
| Hyperinzerce.cz | 16 | 75 % | 56 % | 38 % | 88 % |
| Inzerko.cz | 694 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 211 | 6 000 (196) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 163 | 14 990 (149) | - | 15 250 (14) | 2 % |
| iPhone 17 Pro Max | 256 | 161 | 25 999 (156) | - | 26 500 (5) | 2 % |
| iPhone 16 Pro Max | 256 | 157 | 18 990 (147) | - | 20 725 (10) | 9 % |
| iPhone 15 Pro | 128 | 156 | 13 045 (152) | 13 000 (1) | 13 900 (3) | 7 % |
| iPhone 15 | 128 | 146 | 10 999 (141) | - | 10 500 (5) | 5 % |
| iPhone 16 Pro | 128 | 141 | 16 500 (139) | - | 15 000 (2) | 10 % |
| iPhone 14 Pro | 128 | 138 | 10 000 (127) | - | 11 000 (11) | 10 % |
| iPhone 14 | 128 | 124 | 7 950 (115) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 124 | 19 900 (121) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 16 Pro | 256 | 123 | 18 000 (118) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 119 | 24 490 (113) | - | 27 500 (6) | 12 % |
| iPhone 18 Pro | 256 | 114 | 31 499 (113) | - | 33 500 (1) | 6 % |
| iPhone 15 Pro | 256 | 107 | 14 500 (99) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 98 | 2 500 (78) | - | 4 500 (20) | 80 % |
| iPhone 16 | 128 | 93 | 14 990 (89) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 13 Pro | 128 | 92 | 8 500 (85) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 14 Pro | 256 | 79 | 10 000 (76) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 73 | 6 594 (68) | - | 6 500 (5) | 1 % |
| iPhone 11 | 64 | 70 | 3 000 (58) | - | 2 500 (12) | 20 % |
| iPhone 12 | 64 | 69 | 3 994 (62) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 18 Pro Max | 256 | 66 | 34 500 (66) | - | - | - |
| iPhone 14 Pro Max | 128 | 57 | 11 000 (54) | - | 13 000 (3) | 18 % |
| iPhone SE 2 | 64 | 53 | 2 225 (52) | - | 2 190 (1) | 2 % |
| iPhone 11 | 128 | 48 | 3 500 (36) | - | 3 625 (12) | 4 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 440 | 24 000 |
| 2024 | 2 | 626 | 17 494 |
| 2023 | 3 | 718 | 13 500 |
| 2022 | 4 | 581 | 9 500 |
| 2021 | 5 | 601 | 7 000 |
| 2020 | 6 | 437 | 4 200 |
| 2019 | 7 | 209 | 3 500 |
| 2018 | 8 | 96 | 2 500 |
| 2017 | 9 | 29 | 3 100 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 198 | +6 % |
| new | 126 | +8 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2137 | 100 |
| Jihomoravský | 844 | 100 |
| Moravskoslezský | 696 | 103 |
| Středočeský | 541 | 97 |
| Jihočeský | 284 | 102 |
| Ústecký | 268 | 97 |
| Plzeňský | 199 | 101 |
| Královéhradecký | 192 | 100 |
| Olomoucký | 172 | 104 |
| Zlínský | 171 | 100 |
| Pardubický | 157 | 99 |
| Liberecký | 140 | 96 |
| Vysočina | 93 | 96 |
| Karlovarský | 69 | 97 |
| Neznámý | 30 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 400 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 24 000 | 8 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 10 998 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 400 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 400 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPad Mini | 128 | Bazoš.cz | Královéhradecký | 1 490 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227308555/ipad-mini-4-128gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 500 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227609890/apple-ipad-mini-4.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 64 | Bazoš.cz | Praha | 1 000 | 7 499 | 13 % | [link](https://mobil.bazos.cz/inzerat/227507241/apple-ipad-air-64-gb-a1474-krasny-stav-baterie-91.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 14 400 | 14 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 14 400 | 14 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| Apple Watch Series 11 | 4 | 9.5 |
| iPhone 14 Plus | 22 | 10.2 |
| iPhone 15 Plus | 24 | 10.9 |
| iPhone 17 | 127 | 11.3 |
| iPhone 16 Pro Max | 226 | 11.4 |
| iPhone 17 Pro | 163 | 11.9 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 15 | 142 | 12.7 |
| iPhone 17 Air | 8 | 13.0 |
| iPad (9. gen) | 6 | 13.3 |
| iPhone 18 Pro | 159 | 13.4 |
| iPhone 13 | 189 | 13.8 |
| iPhone 16e | 31 | 13.8 |
| iPhone 16 Pro | 271 | 14.2 |
| iPhone 17 Pro Max | 205 | 14.5 |
| iPhone 15 Pro Max | 124 | 14.9 |
| iPhone 18 Pro Max | 88 | 15.2 |
| iPad | 6 | 15.3 |
| iPhone 12 Pro | 42 | 15.6 |
| Apple Watch Series 10 | 14 | 15.9 |
| iPhone 13 mini | 67 | 16.0 |
| iPhone 16 Plus | 29 | 16.0 |
| iPhone XR | 40 | 16.2 |
| iPhone 15 Pro | 220 | 16.2 |
| iPhone 14 | 117 | 17.1 |
| iPhone 12 | 96 | 17.3 |
| iPhone 12 Pro Max | 29 | 17.6 |
| iPhone 12 mini | 59 | 17.9 |
| iPhone 16 | 83 | 19.1 |
| iPhone SE 2 | 65 | 19.9 |
| iPhone 17e | 14 | 20.1 |
| iPhone 14 Pro Max | 68 | 20.2 |
| iPhone SE 3 | 25 | 20.2 |
| iPad (11. gen) | 11 | 20.6 |
| iPhone 13 Pro Max | 44 | 20.8 |
| iPhone 14 Pro | 137 | 20.8 |
| iPad Pro 11 | 8 | 20.9 |
| iPhone 11 Pro | 23 | 21.3 |
| iPhone 11 | 85 | 21.7 |
| iPad Mini | 9 | 22.0 |
| AirPods Pro | 9 | 22.1 |
| iPhone 13 Pro | 123 | 22.2 |
| iPhone 11 Pro Max | 11 | 22.5 |
| iPhone 7 Plus | 7 | 22.6 |
| iPad Air | 13 | 22.8 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone XS Max | 7 | 23.4 |
| AirPods Max | 4 | 23.8 |
| Apple Watch Series 9 | 3 | 24.7 |
| iPhone SE | 9 | 26.8 |
| Apple Watch SE | 21 | 27.3 |
| iPad Pro 12.9 | 5 | 29.0 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone XS | 9 | 30.9 |
| Apple Watch Ultra 1 | 5 | 31.4 |
| iPhone X | 15 | 31.5 |
| Apple Watch Series 7 | 3 | 32.0 |
| Apple Watch | 39 | 32.5 |
| iPhone 7 | 19 | 33.6 |
| iPhone 8 | 26 | 34.6 |
| iPhone 6 | 7 | 34.9 |
| iPad (7. gen) | 5 | 41.2 |
| Apple Watch Ultra 2 | 3 | 45.0 |
| AirPods Pro 2 | 7 | 46.9 |
