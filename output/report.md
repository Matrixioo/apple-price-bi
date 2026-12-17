# Apple BI - report as of 2026-12-17

Active valid listings: **6515**, days of data: **15** (2026-11-30 - 2026-12-17)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 13872 | 9614 | 1602 | 102 | 42 | 35 | 747 | 170 | 346 | 18 | 868 | 328 | 69 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1646 | 695 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5804 | 87 % | 100 % | 44 % | 42 % |
| Hyperinzerce.cz | 16 | 75 % | 56 % | 38 % | 88 % |
| Inzerko.cz | 695 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 196 | 6 000 (181) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 165 | 14 990 (151) | - | 15 250 (14) | 2 % |
| iPhone 16 Pro Max | 256 | 159 | 18 990 (149) | - | 20 725 (10) | 9 % |
| iPhone 17 Pro Max | 256 | 158 | 25 999 (153) | - | 26 500 (5) | 2 % |
| iPhone 15 Pro | 128 | 155 | 13 000 (151) | 12 800 (1) | 13 900 (3) | 9 % |
| iPhone 16 Pro | 128 | 142 | 16 490 (140) | - | 15 000 (2) | 10 % |
| iPhone 14 Pro | 128 | 140 | 10 490 (129) | - | 11 000 (11) | 5 % |
| iPhone 15 | 128 | 139 | 11 000 (134) | - | 10 500 (5) | 5 % |
| iPhone 14 | 128 | 120 | 7 900 (111) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 16 Pro | 256 | 118 | 18 000 (113) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 118 | 24 495 (112) | - | 27 500 (6) | 12 % |
| iPhone 17 | 256 | 115 | 19 945 (112) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 112 | 31 499 (111) | - | 33 500 (1) | 6 % |
| iPhone 15 Pro | 256 | 105 | 14 500 (97) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 99 | 2 500 (79) | - | 4 500 (20) | 80 % |
| iPhone 13 Pro | 128 | 90 | 8 500 (83) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 83 | 14 990 (79) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 76 | 10 000 (73) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 71 | 6 594 (66) | - | 6 500 (5) | 1 % |
| iPhone 11 | 64 | 70 | 3 000 (58) | - | 2 500 (12) | 20 % |
| iPhone 12 | 64 | 65 | 3 950 (58) | 4 500 (1) | 4 250 (6) | 14 % |
| iPhone 18 Pro Max | 256 | 63 | 34 500 (63) | - | - | - |
| iPhone 14 Pro Max | 128 | 57 | 11 250 (54) | - | 13 000 (3) | 16 % |
| iPhone SE 2 | 64 | 54 | 2 200 (53) | - | 2 190 (1) | 0 % |
| iPad Air | 128 | 49 | 15 000 (47) | - | 13 500 (2) | 11 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 431 | 24 000 |
| 2024 | 2 | 610 | 17 500 |
| 2023 | 3 | 710 | 13 500 |
| 2022 | 4 | 583 | 9 500 |
| 2021 | 5 | 580 | 7 000 |
| 2020 | 6 | 428 | 4 200 |
| 2019 | 7 | 207 | 3 500 |
| 2018 | 8 | 94 | 2 500 |
| 2017 | 9 | 28 | 3 495 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 205 | +7 % |
| new | 127 | +9 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2189 | 100 |
| Jihomoravský | 832 | 100 |
| Moravskoslezský | 662 | 103 |
| Středočeský | 529 | 98 |
| Jihočeský | 272 | 102 |
| Ústecký | 266 | 96 |
| Plzeňský | 201 | 103 |
| Olomoucký | 191 | 106 |
| Královéhradecký | 186 | 99 |
| Zlínský | 174 | 100 |
| Pardubický | 159 | 100 |
| Liberecký | 143 | 95 |
| Vysočina | 106 | 96 |
| Karlovarský | 66 | 96 |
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
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 999 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 999 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 999 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Královéhradecký | 1 490 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227308555/ipad-mini-4-128gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 500 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227609890/apple-ipad-mini-4.php) |
| iPad Air | 64 | Bazoš.cz | Praha | 1 000 | 7 744 | 13 % | [link](https://mobil.bazos.cz/inzerat/227507241/apple-ipad-air-64-gb-a1474-krasny-stav-baterie-91.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 14 999 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 14 999 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| Apple Watch Series 11 | 4 | 9.5 |
| iPhone 14 Plus | 22 | 10.2 |
| iPhone 15 Plus | 24 | 10.9 |
| iPhone 17 | 141 | 11.1 |
| iPad (9. gen) | 7 | 11.7 |
| iPhone 17 Pro | 178 | 11.8 |
| iPhone 16 Pro Max | 240 | 11.8 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 15 | 156 | 12.8 |
| iPhone 18 Pro | 168 | 12.9 |
| iPhone 17 Air | 8 | 13.0 |
| iPad | 7 | 13.3 |
| iPhone 16 Pro | 296 | 13.9 |
| iPhone 13 | 217 | 13.9 |
| iPhone 16e | 32 | 14.5 |
| iPhone 15 Pro Max | 133 | 14.6 |
| iPhone 17 Pro Max | 225 | 14.6 |
| iPhone 16 Plus | 33 | 14.7 |
| iPhone 18 Pro Max | 93 | 14.9 |
| Apple Watch Series 10 | 15 | 15.0 |
| iPhone 12 Pro | 47 | 15.6 |
| iPhone XR | 44 | 16.0 |
| iPhone 15 Pro | 240 | 16.1 |
| iPhone 12 | 106 | 16.2 |
| iPhone 13 mini | 76 | 17.0 |
| iPhone 14 | 124 | 17.3 |
| iPhone 12 Pro Max | 31 | 17.8 |
| iPad (11. gen) | 13 | 18.1 |
| iPad (10. gen) | 4 | 18.2 |
| iPhone 12 mini | 67 | 18.6 |
| iPhone SE 2 | 70 | 18.8 |
| iPhone 16 | 95 | 18.9 |
| iPhone 14 Pro Max | 74 | 19.8 |
| iPhone 14 Pro | 152 | 20.2 |
| iPhone SE 3 | 25 | 20.2 |
| iPad Pro 11 | 8 | 20.9 |
| iPhone 11 Pro | 24 | 21.4 |
| iPhone 13 Pro | 133 | 21.8 |
| iPhone 17e | 17 | 21.8 |
| iPhone 11 | 96 | 21.9 |
| iPhone 13 Pro Max | 48 | 21.9 |
| iPad Mini | 9 | 22.0 |
| AirPods Pro | 9 | 22.1 |
| iPhone 11 Pro Max | 11 | 22.5 |
| iPad Air | 13 | 22.8 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone 7 Plus | 9 | 23.3 |
| iPhone XS Max | 7 | 23.4 |
| AirPods Max | 4 | 23.8 |
| iPhone SE | 10 | 24.3 |
| Apple Watch Series 9 | 3 | 24.7 |
| Apple Watch SE | 23 | 28.0 |
| Apple Watch Series 7 | 4 | 28.5 |
| iPad Pro 12.9 | 5 | 29.0 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone XS | 9 | 30.9 |
| Apple Watch | 40 | 32.4 |
| iPhone X | 17 | 32.9 |
| iPhone 8 | 27 | 34.3 |
| iPhone 6 | 7 | 34.9 |
| iPhone 7 | 20 | 35.0 |
| Apple Watch Ultra 1 | 6 | 36.3 |
| Apple Watch Ultra 2 | 7 | 41.1 |
| iPad (7. gen) | 5 | 41.2 |
| Apple Watch Ultra | 3 | 45.7 |
| AirPods Pro 2 | 7 | 46.9 |
