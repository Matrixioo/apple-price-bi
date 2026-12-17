# Apple BI - report as of 2026-12-17

Active valid listings: **6368**, days of data: **15** (2026-11-30 - 2026-12-17)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 13682 | 9471 | 1587 | 101 | 42 | 35 | 731 | 168 | 346 | 18 | 857 | 326 | 69 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1646 | 695 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 5657 | 87 % | 100 % | 44 % | 42 % |
| Hyperinzerce.cz | 16 | 75 % | 56 % | 38 % | 88 % |
| Inzerko.cz | 695 | 49 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 192 | 6 000 (177) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 162 | 14 990 (148) | - | 15 250 (14) | 2 % |
| iPhone 16 Pro Max | 256 | 152 | 18 990 (142) | - | 20 725 (10) | 9 % |
| iPhone 15 Pro | 128 | 151 | 13 000 (147) | 13 000 (1) | 13 900 (3) | 7 % |
| iPhone 17 Pro Max | 256 | 149 | 26 000 (144) | - | 26 500 (5) | 2 % |
| iPhone 16 Pro | 128 | 138 | 16 490 (136) | - | 15 000 (2) | 10 % |
| iPhone 15 | 128 | 136 | 11 000 (131) | - | 10 500 (5) | 5 % |
| iPhone 14 Pro | 128 | 135 | 10 394 (124) | - | 11 000 (11) | 6 % |
| iPhone 16 Pro | 256 | 118 | 18 000 (113) | - | 19 299 (5) | 7 % |
| iPhone 14 | 128 | 118 | 7 900 (109) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 112 | 19 990 (109) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 17 Pro | 256 | 112 | 24 500 (106) | - | 27 500 (6) | 12 % |
| iPhone 18 Pro | 256 | 108 | 31 500 (107) | - | 33 500 (1) | 6 % |
| iPhone 15 Pro | 256 | 99 | 14 500 (91) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 98 | 2 500 (78) | - | 4 500 (20) | 80 % |
| iPhone 13 Pro | 128 | 87 | 8 500 (80) | 8 500 (1) | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 81 | 14 990 (77) | 15 200 (1) | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 73 | 10 000 (70) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 69 | 6 594 (64) | - | 6 500 (5) | 1 % |
| iPhone 12 | 64 | 65 | 3 950 (58) | 4 500 (1) | 4 250 (6) | 14 % |
| iPhone 11 | 64 | 65 | 3 000 (53) | - | 2 500 (12) | 20 % |
| iPhone 18 Pro Max | 256 | 62 | 34 745 (62) | - | - | - |
| iPhone 14 Pro Max | 128 | 56 | 11 500 (53) | - | 13 000 (3) | 13 % |
| iPhone SE 2 | 64 | 53 | 2 150 (52) | - | 2 190 (1) | 2 % |
| iPad Air | 128 | 47 | 14 999 (45) | - | 13 500 (2) | 11 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 411 | 24 000 |
| 2024 | 2 | 594 | 17 500 |
| 2023 | 3 | 693 | 13 500 |
| 2022 | 4 | 571 | 9 500 |
| 2021 | 5 | 569 | 7 000 |
| 2020 | 6 | 422 | 4 200 |
| 2019 | 7 | 199 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 28 | 3 495 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 202 | +7 % |
| new | 125 | +9 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 2139 | 100 |
| Jihomoravský | 821 | 100 |
| Moravskoslezský | 631 | 103 |
| Středočeský | 525 | 97 |
| Jihočeský | 267 | 103 |
| Ústecký | 259 | 97 |
| Plzeňský | 195 | 103 |
| Olomoucký | 187 | 106 |
| Královéhradecký | 185 | 99 |
| Zlínský | 163 | 100 |
| Pardubický | 156 | 99 |
| Liberecký | 130 | 95 |
| Vysočina | 105 | 96 |
| Karlovarský | 65 | 99 |
| Neznámý | 30 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 745 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 745 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 745 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 745 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 1 000 | 14 500 | 7 % | [link](https://pc.bazos.cz/inzerat/227647901/ipad-air-2.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225311756/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 14 500 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 14 500 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Královéhradecký | 1 490 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227308555/ipad-mini-4-128gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 500 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/227609890/apple-ipad-mini-4.php) |
| iPad Air | 64 | Bazoš.cz | Praha | 1 000 | 7 744 | 13 % | [link](https://mobil.bazos.cz/inzerat/227507241/apple-ipad-air-64-gb-a1474-krasny-stav-baterie-91.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 2 945 | 14 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 2 945 | 14 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |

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
| iPhone 18 Pro | 170 | 12.9 |
| iPhone 17 Air | 8 | 13.0 |
| iPad | 7 | 13.3 |
| iPhone 16 Pro | 296 | 13.9 |
| iPhone 13 | 217 | 13.9 |
| iPhone 16e | 32 | 14.5 |
| iPhone 15 Pro Max | 133 | 14.6 |
| iPhone 17 Pro Max | 225 | 14.6 |
| iPhone 16 Plus | 33 | 14.7 |
| iPhone 18 Pro Max | 95 | 14.8 |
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
