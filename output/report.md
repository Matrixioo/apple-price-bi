# Apple BI - report as of 2026-12-20

Active valid listings: **5298**, days of data: **18** (2026-11-30 - 2026-12-20)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 15101 | 10514 | 1682 | 107 | 46 | 36 | 815 | 187 | 374 | 19 | 971 | 350 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1647 | 696 | 104 | 4 | 1 | 6 | 25 | 8 | 720 | 57 | 5 | 21 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4611 | 87 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 14 | 71 % | 50 % | 29 % | 86 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 195 | 6 000 (180) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro | 128 | 164 | 13 000 (161) | - | 13 900 (3) | 7 % |
| iPhone 15 Pro Max | 256 | 158 | 15 000 (145) | - | 15 500 (13) | 3 % |
| iPhone 17 Pro Max | 256 | 150 | 25 899 (144) | - | 26 500 (6) | 2 % |
| iPhone 16 Pro Max | 256 | 148 | 18 990 (138) | - | 20 725 (10) | 9 % |
| iPhone 14 Pro | 128 | 143 | 10 000 (132) | - | 11 000 (11) | 10 % |
| iPhone 15 | 128 | 141 | 11 000 (137) | - | 10 845 (4) | 1 % |
| iPhone 16 Pro | 128 | 135 | 16 490 (133) | - | 15 000 (2) | 10 % |
| iPhone 16 Pro | 256 | 121 | 18 000 (116) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 121 | 24 000 (115) | - | 27 500 (6) | 15 % |
| iPhone 14 | 128 | 114 | 7 990 (105) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 111 | 19 500 (108) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 104 | 31 000 (103) | - | 33 500 (1) | 8 % |
| iPhone 15 Pro | 256 | 104 | 14 500 (96) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 99 | 2 800 (79) | - | 4 500 (20) | 61 % |
| iPhone 16 | 128 | 84 | 14 590 (81) | - | 17 000 (3) | 17 % |
| iPhone 13 Pro | 128 | 83 | 8 500 (76) | 8 300 (1) | 9 500 (6) | 14 % |
| iPhone 14 Pro | 256 | 70 | 10 000 (67) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 69 | 6 699 (64) | - | 6 500 (5) | 3 % |
| iPhone 11 | 64 | 66 | 3 000 (56) | - | 2 700 (10) | 11 % |
| iPhone 18 Pro Max | 256 | 62 | 34 500 (62) | - | - | - |
| iPhone 12 | 64 | 57 | 3 900 (50) | 4 500 (1) | 4 250 (6) | 15 % |
| iPhone 14 Pro Max | 128 | 52 | 11 500 (49) | - | 13 000 (3) | 13 % |
| iPhone 12 mini | 64 | 52 | 4 000 (51) | - | 5 500 (1) | 38 % |
| iPhone SE 2 | 64 | 50 | 2 000 (49) | - | 2 190 (1) | 9 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 444 | 24 000 |
| 2024 | 2 | 589 | 17 490 |
| 2023 | 3 | 721 | 13 500 |
| 2022 | 4 | 565 | 9 500 |
| 2021 | 5 | 559 | 7 000 |
| 2020 | 6 | 395 | 4 450 |
| 2019 | 7 | 196 | 3 500 |
| 2018 | 8 | 89 | 2 500 |
| 2017 | 9 | 32 | 2 800 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 151 | +7 % |
| new | 90 | +11 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1686 | 100 |
| Jihomoravský | 688 | 100 |
| Moravskoslezský | 521 | 103 |
| Středočeský | 457 | 97 |
| Jihočeský | 240 | 105 |
| Ústecký | 226 | 95 |
| Olomoucký | 166 | 106 |
| Plzeňský | 165 | 100 |
| Královéhradecký | 149 | 100 |
| Zlínský | 140 | 100 |
| Pardubický | 139 | 98 |
| Liberecký | 116 | 97 |
| Vysočina | 95 | 99 |
| Karlovarský | 46 | 96 |
| Neznámý | 23 | 94 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 999 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/225386024/iphone-18-pro-max-256-gb-burgundska.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 17 Pro Max | 2048 | Bazoš.cz | Praha | 2 000 | 38 500 | 5 % | [link](https://mobil.bazos.cz/inzerat/225571952/iphone-17-pro-max-2tb.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Jihomoravský | 1 999 | 34 500 | 6 % | [link](https://mobil.bazos.cz/inzerat/225426672/iphone-18-pro-max-256gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 800 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 744 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 744 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 744 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 150 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 150 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 744 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 095 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 744 | 14 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 4 | 7.2 |
| Apple Watch Series 11 | 5 | 8.6 |
| iPhone 14 Plus | 26 | 10.5 |
| iPhone 15 Plus | 24 | 10.9 |
| iPhone 17 Air | 10 | 11.0 |
| Apple Watch Ultra 3 | 17 | 11.2 |
| iPhone 16 Pro Max | 288 | 11.7 |
| iPhone 17 Pro | 212 | 11.8 |
| iPhone 17 | 173 | 12.2 |
| iPhone 18 Pro | 212 | 12.9 |
| iPhone 15 | 179 | 13.3 |
| iPhone 16e | 36 | 13.6 |
| iPhone 16 Pro | 352 | 13.8 |
| iPad | 9 | 13.9 |
| iPhone 13 | 274 | 14.2 |
| iPhone 17 Pro Max | 279 | 14.4 |
| iPhone 15 Pro Max | 169 | 14.8 |
| Apple Watch Series 10 | 21 | 14.9 |
| iPhone XR | 53 | 15.2 |
| iPhone 16 Plus | 42 | 15.4 |
| iPhone 12 Pro | 59 | 15.6 |
| iPhone 12 | 134 | 15.9 |
| iPhone 18 Pro Max | 122 | 16.3 |
| iPad (9. gen) | 9 | 16.3 |
| iPhone 14 | 149 | 16.7 |
| iPhone 15 Pro | 282 | 16.8 |
| iPhone 13 mini | 94 | 17.1 |
| iPhone 17e | 23 | 17.3 |
| iPhone 16 | 121 | 17.6 |
| iPhone 12 Pro Max | 35 | 17.9 |
| iPad Mini | 13 | 17.9 |
| iPad Air | 26 | 18.2 |
| iPhone SE 2 | 89 | 18.8 |
| iPad (11. gen) | 16 | 19.0 |
| iPad (10. gen) | 5 | 19.2 |
| iPhone 14 Pro Max | 96 | 19.4 |
| iPhone 12 mini | 77 | 19.6 |
| iPhone 14 Pro | 184 | 19.7 |
| iPhone XS Max | 9 | 20.0 |
| AirPods Pro | 10 | 20.1 |
| iPhone 11 Pro | 29 | 20.4 |
| iPhone 11 | 115 | 20.7 |
| AirPods Max | 5 | 21.0 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone SE 3 | 28 | 21.5 |
| Apple Watch Series 9 | 4 | 21.8 |
| iPhone 13 Pro | 160 | 21.9 |
| iPad Pro 11 | 10 | 22.7 |
| iPhone 13 Pro Max | 60 | 23.1 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 7 | 5 | 23.4 |
| iPhone SE | 12 | 23.4 |
| iPhone 11 Pro Max | 12 | 25.7 |
| Apple Watch SE | 25 | 26.1 |
| iPhone 8 Plus | 6 | 28.7 |
| iPhone 6 | 9 | 30.9 |
| iPhone X | 18 | 31.2 |
| Apple Watch | 47 | 31.8 |
| iPhone XS | 18 | 32.7 |
| iPhone 8 | 33 | 33.0 |
| iPad Pro 12.9 | 6 | 34.2 |
| iPhone 7 | 25 | 35.6 |
| Apple Watch Ultra 2 | 8 | 36.1 |
| Apple Watch Ultra 1 | 6 | 36.3 |
| iPad (7. gen) | 5 | 41.2 |
| Apple Watch Series 8 | 5 | 41.6 |
| Apple Watch Ultra | 6 | 44.3 |
| iPhone 5 | 3 | 46.7 |
| AirPods Pro 2 | 7 | 46.9 |
