# Apple BI - report as of 2026-12-29

Active valid listings: **5330**, days of data: **27** (2026-11-30 - 2026-12-29)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 18681 | 13132 | 1916 | 137 | 62 | 50 | 968 | 244 | 454 | 23 | 1278 | 417 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1664 | 709 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4648 | 88 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 69 % |
| Inzerko.cz | 669 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 191 | 6 000 (178) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 176 | 13 000 (172) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 169 | 14 900 (156) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro | 128 | 155 | 16 000 (153) | - | 15 000 (2) | 7 % |
| iPhone 15 | 128 | 150 | 11 000 (146) | - | 10 845 (4) | 1 % |
| iPhone 14 Pro | 128 | 146 | 10 000 (134) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro Max | 256 | 143 | 18 250 (132) | - | 20 700 (11) | 13 % |
| iPhone 16 Pro | 256 | 134 | 17 990 (128) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 127 | 25 900 (121) | - | 26 500 (6) | 2 % |
| iPhone 17 Pro | 256 | 126 | 23 900 (120) | - | 27 500 (6) | 15 % |
| iPhone 14 | 128 | 118 | 7 900 (109) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 114 | 13 999 (106) | - | 16 500 (8) | 18 % |
| iPhone 17 | 256 | 108 | 19 500 (105) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 94 | 30 900 (93) | - | 33 500 (1) | 8 % |
| iPhone 13 Pro | 128 | 91 | 8 000 (86) | - | 9 500 (5) | 19 % |
| Apple Watch | ? | 85 | 3 000 (65) | - | 4 500 (20) | 50 % |
| iPhone 16 | 128 | 84 | 14 990 (81) | - | 17 000 (3) | 13 % |
| iPhone 13 mini | 128 | 65 | 6 800 (60) | - | 6 500 (5) | 5 % |
| iPhone 14 Pro Max | 128 | 64 | 10 999 (61) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 63 | 4 000 (56) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 11 | 64 | 63 | 3 000 (53) | - | 2 700 (10) | 11 % |
| iPhone 14 Pro | 256 | 60 | 9 999 (57) | - | 15 000 (3) | 50 % |
| iPhone 18 Pro Max | 256 | 53 | 34 490 (53) | - | - | - |
| iPhone 12 mini | 64 | 52 | 4 500 (51) | - | 5 500 (1) | 22 % |
| iPhone SE 2 | 64 | 52 | 2 100 (52) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 430 | 23 894 |
| 2024 | 2 | 627 | 17 000 |
| 2023 | 3 | 762 | 13 500 |
| 2022 | 4 | 580 | 9 500 |
| 2021 | 5 | 553 | 7 000 |
| 2020 | 6 | 401 | 4 499 |
| 2019 | 7 | 208 | 3 500 |
| 2018 | 8 | 92 | 2 500 |
| 2017 | 9 | 25 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 152 | +9 % |
| new | 95 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1717 | 100 |
| Jihomoravský | 685 | 100 |
| Moravskoslezský | 511 | 103 |
| Středočeský | 449 | 96 |
| Jihočeský | 247 | 103 |
| Ústecký | 211 | 95 |
| Plzeňský | 175 | 100 |
| Olomoucký | 160 | 109 |
| Královéhradecký | 154 | 100 |
| Zlínský | 135 | 100 |
| Liberecký | 132 | 96 |
| Pardubický | 128 | 100 |
| Vysočina | 112 | 97 |
| Karlovarský | 69 | 99 |
| Neznámý | 20 | 92 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 490 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 950 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 800 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 249 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 950 | 8 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 800 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 250 | 11 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 950 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 950 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 250 | 14 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 950 | 14 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| iPhone SE 1 | 6 | 6.2 |
| Apple Watch Ultra 4 | 6 | 7.2 |
| iPhone 16 Pro Max | 415 | 12.3 |
| iPhone 14 Plus | 34 | 12.6 |
| iPhone 18 Pro | 307 | 13.0 |
| iPad Pro 13 | 3 | 13.0 |
| Apple Watch Ultra 3 | 25 | 13.3 |
| iPhone 17 Pro | 314 | 13.6 |
| iPhone 17 Pro Max | 423 | 13.7 |
| iPhone 16 Pro | 489 | 13.9 |
| iPhone 17 | 241 | 13.9 |
| iPhone 15 Plus | 37 | 14.0 |
| iPhone 16 Plus | 52 | 14.2 |
| iPad (10. gen) | 9 | 14.4 |
| iPhone 16e | 58 | 14.8 |
| iPhone 15 | 252 | 15.2 |
| iPhone 13 | 407 | 15.2 |
| Apple Watch Series 10 | 31 | 15.8 |
| iPhone 16 | 181 | 15.9 |
| iPhone XR | 73 | 16.0 |
| iPhone 18 Pro Max | 185 | 16.2 |
| iPhone 15 Pro | 390 | 16.5 |
| iPhone 15 Pro Max | 251 | 16.6 |
| iPhone 13 mini | 151 | 17.0 |
| iPhone 14 Pro Max | 139 | 17.3 |
| iPhone 14 | 217 | 17.3 |
| iPhone 17 Air | 17 | 17.6 |
| iPhone 12 Pro | 90 | 17.8 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone 17e | 30 | 18.1 |
| iPhone 14 Pro | 296 | 18.4 |
| iPhone SE 2 | 129 | 18.5 |
| iPhone 12 | 199 | 18.6 |
| iPhone XS Max | 13 | 19.2 |
| iPad Pro 11 | 14 | 19.9 |
| iPad (9. gen) | 11 | 20.1 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPad | 14 | 20.4 |
| AirPods Max | 9 | 20.6 |
| iPhone 12 Pro Max | 50 | 20.8 |
| iPad Air | 47 | 21.0 |
| iPhone 16 Promax | 6 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 11 | 177 | 21.5 |
| iPhone 12 mini | 121 | 21.7 |
| iPhone SE 3 | 42 | 21.9 |
| iPhone 13 Pro | 225 | 22.4 |
| Apple Watch SE | 41 | 22.6 |
| iPhone 13 Pro Max | 80 | 22.8 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 9 | 9 | 23.7 |
| iPhone 5 | 7 | 23.7 |
| iPhone SE | 28 | 23.8 |
| iPad Mini | 17 | 23.9 |
| iPhone 11 Pro | 46 | 24.9 |
| iPad (5. gen) | 3 | 25.0 |
| iPad (8. gen) | 4 | 26.2 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPad (7. gen) | 8 | 27.6 |
| Apple Watch Ultra 1 | 8 | 28.2 |
| iPhone 6 | 11 | 28.7 |
| AirPods Pro | 16 | 29.6 |
| Apple Watch | 73 | 30.8 |
| iPhone X | 32 | 31.5 |
| Apple Watch Series 11 | 13 | 31.9 |
| AirPods 3 | 4 | 32.5 |
| iPhone 8 | 50 | 32.9 |
| iPad Pro 12.9 | 7 | 33.3 |
| iPhone XS | 32 | 33.4 |
| Apple Watch Ultra 2 | 13 | 34.7 |
| iPhone 8 Plus | 12 | 35.2 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPad Pro | 7 | 35.9 |
| iPhone 7 | 34 | 37.1 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 10 | 39.1 |
| AirPods 4 | 3 | 50.3 |
