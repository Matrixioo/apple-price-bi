# Apple BI - report as of 2026-12-28

Active valid listings: **5335**, days of data: **26** (2026-11-30 - 2026-12-28)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 18257 | 12838 | 1889 | 134 | 60 | 49 | 949 | 238 | 448 | 23 | 1219 | 410 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1664 | 709 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4653 | 88 % | 100 % | 50 % | 44 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 69 % |
| Inzerko.cz | 669 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 190 | 6 000 (177) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 175 | 13 000 (171) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 171 | 14 900 (158) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro | 128 | 148 | 16 000 (146) | - | 15 000 (2) | 7 % |
| iPhone 16 Pro Max | 256 | 146 | 18 500 (135) | - | 20 700 (11) | 12 % |
| iPhone 15 | 128 | 145 | 11 000 (141) | - | 10 845 (4) | 1 % |
| iPhone 14 Pro | 128 | 140 | 10 490 (128) | - | 10 500 (12) | 0 % |
| iPhone 16 Pro | 256 | 138 | 18 000 (132) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 129 | 25 500 (123) | - | 26 500 (6) | 4 % |
| iPhone 17 Pro | 256 | 122 | 24 000 (116) | - | 27 500 (6) | 15 % |
| iPhone 14 | 128 | 113 | 7 900 (104) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 110 | 14 445 (102) | - | 16 500 (8) | 14 % |
| iPhone 17 | 256 | 110 | 19 500 (107) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 95 | 30 990 (94) | - | 33 500 (1) | 8 % |
| iPhone 13 Pro | 128 | 92 | 8 000 (87) | - | 9 500 (5) | 19 % |
| Apple Watch | ? | 87 | 3 000 (67) | - | 4 500 (20) | 50 % |
| iPhone 16 | 128 | 87 | 14 990 (84) | - | 17 000 (3) | 13 % |
| iPhone 13 mini | 128 | 72 | 6 590 (67) | - | 6 500 (5) | 1 % |
| iPhone 14 Pro Max | 128 | 64 | 10 998 (61) | - | 13 000 (3) | 18 % |
| iPhone 11 | 64 | 63 | 3 000 (53) | - | 2 700 (10) | 11 % |
| iPhone 14 Pro | 256 | 61 | 10 000 (58) | - | 15 000 (3) | 50 % |
| iPhone 12 | 64 | 57 | 4 000 (50) | 4 500 (1) | 4 250 (6) | 12 % |
| iPhone 12 mini | 64 | 53 | 4 500 (52) | - | 5 500 (1) | 22 % |
| iPhone SE 2 | 64 | 52 | 2 150 (52) | - | - | - |
| iPhone 18 Pro Max | 256 | 51 | 34 500 (51) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 427 | 23 900 |
| 2024 | 2 | 624 | 17 000 |
| 2023 | 3 | 760 | 13 500 |
| 2022 | 4 | 564 | 9 700 |
| 2021 | 5 | 566 | 7 000 |
| 2020 | 6 | 404 | 4 500 |
| 2019 | 7 | 210 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 25 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 152 | +9 % |
| new | 93 | +13 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1723 | 100 |
| Jihomoravský | 672 | 100 |
| Moravskoslezský | 536 | 103 |
| Středočeský | 444 | 97 |
| Jihočeský | 251 | 102 |
| Ústecký | 219 | 95 |
| Plzeňský | 178 | 100 |
| Olomoucký | 159 | 108 |
| Královéhradecký | 154 | 100 |
| Zlínský | 131 | 100 |
| Pardubický | 128 | 100 |
| Liberecký | 121 | 97 |
| Vysočina | 113 | 97 |
| Karlovarský | 66 | 98 |
| Neznámý | 20 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 950 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 24 499 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 950 | 8 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 250 | 11 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 950 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 950 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 250 | 14 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 950 | 14 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 5 | 6.4 |
| iPhone SE 1 | 5 | 7.0 |
| iPhone 16 Pro Max | 398 | 11.7 |
| iPhone 14 Plus | 33 | 12.9 |
| iPad Pro 13 | 3 | 13.0 |
| iPhone 18 Pro | 296 | 13.1 |
| iPhone 16 Pro | 480 | 13.5 |
| iPhone 17 Pro | 308 | 13.6 |
| iPhone 17 | 232 | 13.7 |
| Apple Watch Ultra 3 | 24 | 13.8 |
| iPhone 17 Pro Max | 412 | 13.9 |
| iPad (10. gen) | 9 | 14.4 |
| iPhone 16 Plus | 50 | 14.5 |
| iPhone 15 Plus | 35 | 14.5 |
| iPhone 13 | 383 | 14.9 |
| iPhone 15 | 245 | 15.0 |
| iPhone 16e | 54 | 15.3 |
| iPhone XR | 71 | 15.5 |
| iPhone 15 Pro Max | 237 | 15.5 |
| iPhone 16 | 175 | 15.9 |
| Apple Watch Series 10 | 30 | 16.2 |
| iPhone 18 Pro Max | 180 | 16.5 |
| iPhone 15 Pro | 374 | 16.6 |
| iPhone 14 Pro Max | 132 | 17.3 |
| iPhone 13 mini | 141 | 17.6 |
| iPhone 17 Air | 17 | 17.6 |
| iPhone 14 | 215 | 17.7 |
| iPhone 12 | 187 | 17.7 |
| iPhone SE 2 | 126 | 18.0 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone 14 Pro | 289 | 18.3 |
| iPhone 12 Pro | 85 | 18.5 |
| iPhone 17e | 28 | 18.5 |
| iPhone XS Max | 13 | 19.2 |
| iPhone 12 Pro Max | 46 | 19.8 |
| iPad Pro 11 | 13 | 20.1 |
| iPad (9. gen) | 11 | 20.1 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPad Air | 45 | 20.4 |
| iPad | 14 | 20.4 |
| AirPods Max | 9 | 20.6 |
| iPhone 16 Promax | 6 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 11 | 167 | 21.4 |
| iPhone 12 mini | 113 | 21.5 |
| Apple Watch Series 9 | 7 | 21.6 |
| iPad Mini | 16 | 21.8 |
| iPhone SE | 23 | 21.9 |
| iPhone 13 Pro | 220 | 22.3 |
| Apple Watch SE | 41 | 22.6 |
| iPhone SE 3 | 39 | 22.7 |
| iPhone 13 Pro Max | 79 | 22.7 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone 11 Pro | 42 | 24.7 |
| iPad (5. gen) | 3 | 25.0 |
| AirPods Pro | 14 | 25.9 |
| iPad (8. gen) | 4 | 26.2 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPhone 5 | 6 | 27.3 |
| iPad (7. gen) | 8 | 27.6 |
| iPhone 6 | 11 | 28.7 |
| Apple Watch | 71 | 30.2 |
| iPhone X | 32 | 31.5 |
| iPad Pro | 6 | 31.7 |
| Apple Watch Series 11 | 13 | 31.9 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| iPhone XS | 32 | 33.4 |
| iPhone 8 | 48 | 33.9 |
| Apple Watch Ultra 2 | 13 | 34.7 |
| iPhone 8 Plus | 12 | 35.2 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPhone 7 | 32 | 36.6 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 10 | 39.1 |
| AirPods 4 | 3 | 50.3 |
