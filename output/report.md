# Apple BI - report as of 2026-12-19

Active valid listings: **5288**, days of data: **17** (2026-11-30 - 2026-12-19)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 14673 | 10206 | 1657 | 106 | 44 | 36 | 791 | 181 | 365 | 19 | 929 | 339 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1647 | 696 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4600 | 87 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 15 | 73 % | 53 % | 33 % | 87 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 192 | 6 000 (177) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 159 | 14 995 (146) | - | 15 500 (13) | 3 % |
| iPhone 15 Pro | 128 | 158 | 13 190 (155) | - | 13 900 (3) | 5 % |
| iPhone 17 Pro Max | 256 | 149 | 25 990 (143) | - | 26 500 (6) | 2 % |
| iPhone 16 Pro Max | 256 | 148 | 18 675 (138) | - | 20 725 (10) | 11 % |
| iPhone 14 Pro | 128 | 142 | 10 000 (131) | - | 11 000 (11) | 10 % |
| iPhone 16 Pro | 128 | 134 | 16 490 (132) | - | 15 000 (2) | 10 % |
| iPhone 15 | 128 | 134 | 11 445 (130) | - | 10 845 (4) | 6 % |
| iPhone 16 Pro | 256 | 118 | 18 000 (113) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 118 | 24 245 (112) | - | 27 500 (6) | 13 % |
| iPhone 14 | 128 | 111 | 7 970 (102) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 110 | 19 500 (107) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 105 | 31 490 (104) | - | 33 500 (1) | 6 % |
| iPhone 15 Pro | 256 | 105 | 14 500 (97) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 97 | 2 700 (77) | - | 4 500 (20) | 67 % |
| iPhone 13 Pro | 128 | 82 | 8 500 (75) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 82 | 14 945 (78) | 15 200 (1) | 17 000 (3) | 14 % |
| iPhone 14 Pro | 256 | 74 | 9 999 (71) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 67 | 6 700 (62) | - | 6 500 (5) | 3 % |
| iPhone 18 Pro Max | 256 | 65 | 34 500 (65) | - | - | - |
| iPhone 11 | 64 | 64 | 3 000 (54) | - | 2 700 (10) | 11 % |
| iPhone 12 | 64 | 59 | 3 900 (52) | 4 500 (1) | 4 250 (6) | 15 % |
| iPhone 14 Pro Max | 128 | 54 | 11 500 (51) | - | 13 000 (3) | 13 % |
| iPhone SE 2 | 64 | 51 | 2 150 (50) | - | 2 190 (1) | 2 % |
| iPhone 12 mini | 64 | 50 | 4 200 (49) | - | 5 500 (1) | 31 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 433 | 24 000 |
| 2024 | 2 | 582 | 17 490 |
| 2023 | 3 | 709 | 13 500 |
| 2022 | 4 | 571 | 9 700 |
| 2021 | 5 | 551 | 7 000 |
| 2020 | 6 | 401 | 4 290 |
| 2019 | 7 | 191 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 30 | 3 295 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 158 | +7 % |
| new | 91 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1697 | 100 |
| Jihomoravský | 682 | 100 |
| Moravskoslezský | 480 | 102 |
| Středočeský | 457 | 97 |
| Jihočeský | 237 | 103 |
| Ústecký | 223 | 95 |
| Plzeňský | 173 | 101 |
| Olomoucký | 164 | 105 |
| Královéhradecký | 148 | 100 |
| Zlínský | 140 | 99 |
| Pardubický | 137 | 98 |
| Liberecký | 118 | 96 |
| Vysočina | 95 | 98 |
| Karlovarský | 48 | 98 |
| Neznámý | 22 | 93 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 10 994 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 445 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 744 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 744 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 744 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 744 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 100 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 100 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 095 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 744 | 14 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 3 | 5.7 |
| Apple Watch Series 11 | 4 | 9.5 |
| iPhone 14 Plus | 24 | 10.1 |
| iPhone 15 Plus | 24 | 10.9 |
| iPhone 17 Air | 10 | 11.0 |
| iPhone 16 Pro Max | 277 | 11.6 |
| iPhone 17 Pro | 197 | 11.8 |
| Apple Watch Ultra 3 | 16 | 11.9 |
| iPhone 17 | 166 | 11.9 |
| iPhone 18 Pro | 201 | 12.6 |
| iPhone 15 | 177 | 13.0 |
| iPad | 7 | 13.3 |
| iPhone 15 Pro Max | 155 | 13.4 |
| iPhone 16e | 36 | 13.6 |
| iPhone 16 Pro | 337 | 13.7 |
| iPhone 17 Pro Max | 266 | 14.0 |
| iPhone 13 | 265 | 14.2 |
| iPhone 16 Plus | 41 | 14.8 |
| iPhone 12 Pro | 57 | 15.1 |
| iPhone 12 | 127 | 15.5 |
| iPhone XR | 52 | 15.5 |
| Apple Watch Series 10 | 19 | 15.6 |
| iPhone 15 Pro | 266 | 15.7 |
| iPhone 18 Pro Max | 114 | 16.2 |
| iPad (9. gen) | 9 | 16.3 |
| iPhone 12 Pro Max | 34 | 16.6 |
| iPhone 14 | 145 | 16.8 |
| iPhone 13 mini | 92 | 17.4 |
| iPhone 17e | 22 | 18.0 |
| iPhone 16 | 113 | 18.0 |
| iPad (11. gen) | 13 | 18.1 |
| iPad (10. gen) | 4 | 18.2 |
| iPhone SE 2 | 83 | 18.9 |
| iPhone 12 mini | 75 | 19.3 |
| iPhone 11 Pro | 27 | 19.6 |
| iPhone 14 Pro | 171 | 20.0 |
| iPhone 14 Pro Max | 84 | 20.0 |
| AirPods Pro | 10 | 20.1 |
| iPad Mini | 11 | 20.4 |
| iPhone 11 | 113 | 20.5 |
| AirPods Max | 5 | 21.0 |
| iPad Air | 21 | 21.3 |
| iPhone XS Max | 8 | 21.4 |
| iPhone SE 3 | 28 | 21.5 |
| Apple Watch Series 9 | 4 | 21.8 |
| iPhone 13 Pro | 153 | 21.8 |
| iPhone 7 Plus | 11 | 22.2 |
| iPhone 11 Pro Max | 11 | 22.5 |
| iPad Pro 11 | 10 | 22.7 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 7 | 5 | 23.4 |
| iPhone SE | 12 | 23.4 |
| iPhone 13 Pro Max | 57 | 23.5 |
| Apple Watch SE | 23 | 28.0 |
| iPhone 8 Plus | 5 | 29.4 |
| iPhone XS | 14 | 30.0 |
| iPhone 6 | 9 | 30.9 |
| Apple Watch | 47 | 31.6 |
| iPhone X | 17 | 32.9 |
| iPhone 8 | 32 | 33.9 |
| iPad Pro 12.9 | 6 | 34.2 |
| iPhone 7 | 25 | 35.6 |
| Apple Watch Ultra 2 | 8 | 36.1 |
| Apple Watch Ultra 1 | 6 | 36.3 |
| iPad (7. gen) | 5 | 41.2 |
| Apple Watch Series 8 | 5 | 41.6 |
| AirPods Pro 2 | 7 | 46.9 |
| Apple Watch Ultra | 5 | 50.4 |
