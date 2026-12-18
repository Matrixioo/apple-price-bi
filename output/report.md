# Apple BI - report as of 2026-12-18

Active valid listings: **6465**, days of data: **16** (2026-11-30 - 2026-12-18)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 14267 | 9920 | 1623 | 102 | 43 | 35 | 766 | 177 | 352 | 18 | 900 | 331 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1647 | 696 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5754 | 87 % | 100 % | 44 % | 42 % |
| Hyperinzerce.cz | 15 | 73 % | 53 % | 33 % | 87 % |
| Inzerko.cz | 696 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 190 | 6 000 (175) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 163 | 15 000 (149) | - | 15 250 (14) | 2 % |
| iPhone 15 Pro | 128 | 156 | 13 350 (153) | - | 13 900 (3) | 4 % |
| iPhone 16 Pro Max | 256 | 152 | 18 945 (142) | - | 20 725 (10) | 9 % |
| iPhone 17 Pro Max | 256 | 152 | 25 990 (146) | - | 26 500 (6) | 2 % |
| iPhone 16 Pro | 128 | 139 | 16 490 (137) | - | 15 000 (2) | 10 % |
| iPhone 14 Pro | 128 | 138 | 10 000 (127) | - | 11 000 (11) | 10 % |
| iPhone 15 | 128 | 133 | 11 445 (128) | - | 10 500 (5) | 9 % |
| iPhone 16 Pro | 256 | 118 | 18 000 (113) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 117 | 24 499 (111) | - | 27 500 (6) | 12 % |
| iPhone 14 | 128 | 113 | 7 900 (104) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 113 | 19 500 (110) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 106 | 31 499 (105) | - | 33 500 (1) | 6 % |
| iPhone 15 Pro | 256 | 104 | 14 500 (96) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 98 | 2 750 (78) | - | 4 500 (20) | 64 % |
| iPhone 13 Pro | 128 | 83 | 8 500 (76) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 80 | 14 945 (76) | 15 200 (1) | 17 000 (3) | 14 % |
| iPhone 14 Pro | 256 | 75 | 10 000 (72) | - | 15 000 (3) | 50 % |
| iPhone 18 Pro Max | 256 | 71 | 34 990 (71) | - | - | - |
| iPhone 11 | 64 | 67 | 3 000 (55) | - | 2 500 (12) | 20 % |
| iPhone 13 mini | 128 | 66 | 6 599 (61) | - | 6 500 (5) | 2 % |
| iPhone 12 | 64 | 61 | 3 900 (54) | 4 500 (1) | 4 250 (6) | 15 % |
| iPhone 14 Pro Max | 128 | 52 | 11 500 (49) | - | 13 000 (3) | 13 % |
| iPad Air | 128 | 51 | 14 999 (49) | - | 13 500 (2) | 11 % |
| iPhone SE 2 | 64 | 51 | 2 150 (50) | - | 2 190 (1) | 2 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 425 | 24 000 |
| 2024 | 2 | 599 | 17 500 |
| 2023 | 3 | 706 | 13 500 |
| 2022 | 4 | 566 | 9 700 |
| 2021 | 5 | 557 | 7 000 |
| 2020 | 6 | 413 | 4 250 |
| 2019 | 7 | 197 | 3 500 |
| 2018 | 8 | 94 | 2 500 |
| 2017 | 9 | 29 | 3 490 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 211 | +7 % |
| new | 126 | +11 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2200 | 100 |
| Jihomoravský | 823 | 100 |
| Moravskoslezský | 607 | 101 |
| Středočeský | 523 | 97 |
| Jihočeský | 273 | 103 |
| Ústecký | 270 | 96 |
| Plzeňský | 201 | 101 |
| Olomoucký | 188 | 105 |
| Královéhradecký | 183 | 100 |
| Zlínský | 169 | 100 |
| Pardubický | 168 | 99 |
| Liberecký | 137 | 95 |
| Vysočina | 110 | 96 |
| Karlovarský | 65 | 96 |
| Neznámý | 30 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 990 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 990 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 990 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 400 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 990 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 990 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 050 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 050 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Mini | 128 | Bazoš.cz | Královéhradecký | 1 490 | 11 250 | 13 % | [link](https://pc.bazos.cz/inzerat/227308555/ipad-mini-4-128gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 14 990 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 11 250 | 13 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 500 | 11 250 | 13 % | [link](https://pc.bazos.cz/inzerat/227609890/apple-ipad-mini-4.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| Apple Watch Series 11 | 4 | 9.5 |
| iPhone 14 Plus | 24 | 10.1 |
| iPhone 15 Plus | 24 | 10.9 |
| iPhone 17 Air | 10 | 11.0 |
| iPhone 17 Pro | 189 | 11.4 |
| iPhone 16 Pro Max | 259 | 11.5 |
| iPhone 17 | 153 | 11.7 |
| iPhone 18 Pro | 186 | 12.3 |
| Apple Watch Ultra 3 | 13 | 12.7 |
| iPhone 15 | 171 | 12.8 |
| iPad | 7 | 13.3 |
| iPhone 13 | 250 | 13.3 |
| iPhone 16 Pro | 317 | 13.5 |
| iPhone 16e | 34 | 13.8 |
| iPhone 15 Pro Max | 144 | 13.8 |
| iPhone 17 Pro Max | 249 | 13.9 |
| iPhone 18 Pro Max | 99 | 14.3 |
| iPhone 12 Pro | 53 | 14.6 |
| iPhone 16 Plus | 37 | 14.8 |
| Apple Watch Series 10 | 17 | 14.8 |
| iPhone 15 Pro | 254 | 15.7 |
| iPhone 12 | 116 | 16.0 |
| iPhone 13 mini | 86 | 16.1 |
| iPhone XR | 47 | 16.5 |
| iPhone 14 | 138 | 16.9 |
| iPhone 12 Pro Max | 31 | 17.8 |
| iPad (9. gen) | 8 | 17.9 |
| iPad (11. gen) | 13 | 18.1 |
| iPad (10. gen) | 4 | 18.2 |
| iPhone 16 | 105 | 18.7 |
| iPhone SE 2 | 78 | 18.7 |
| iPhone 12 mini | 75 | 19.3 |
| iPhone 14 Pro Max | 80 | 19.3 |
| iPhone SE 3 | 26 | 20.0 |
| iPhone 14 Pro | 163 | 20.1 |
| iPhone 11 Pro | 26 | 20.2 |
| iPhone 17e | 19 | 20.3 |
| iPad Mini | 11 | 20.4 |
| iPhone 11 | 108 | 20.8 |
| iPhone 13 Pro | 146 | 20.9 |
| Apple Watch Series 9 | 4 | 21.8 |
| iPad Air | 20 | 21.8 |
| AirPods Pro | 9 | 22.1 |
| iPad Pro 11 | 9 | 22.1 |
| iPhone SE | 11 | 22.3 |
| iPhone 11 Pro Max | 11 | 22.5 |
| iPhone 13 Pro Max | 52 | 23.1 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 7 | 5 | 23.4 |
| iPhone XS Max | 7 | 23.4 |
| AirPods Max | 4 | 23.8 |
| iPhone 7 Plus | 10 | 24.2 |
| Apple Watch SE | 23 | 28.0 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone 6 | 9 | 30.9 |
| iPhone XS | 11 | 31.1 |
| Apple Watch | 45 | 31.3 |
| iPhone 8 | 29 | 32.7 |
| iPhone X | 17 | 32.9 |
| iPhone 7 | 23 | 33.4 |
| iPad Pro 12.9 | 6 | 34.2 |
| Apple Watch Ultra 2 | 8 | 36.1 |
| Apple Watch Ultra 1 | 6 | 36.3 |
| Apple Watch Series 8 | 4 | 36.8 |
| iPad (7. gen) | 5 | 41.2 |
| AirPods Pro 2 | 7 | 46.9 |
| Apple Watch Ultra | 5 | 50.4 |
