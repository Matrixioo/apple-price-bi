# Apple BI - report as of 2026-12-23

Active valid listings: **5286**, days of data: **21** (2026-11-30 - 2026-12-23)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 16467 | 11530 | 1760 | 121 | 53 | 39 | 894 | 205 | 408 | 20 | 1064 | 373 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1658 | 704 | 105 | 4 | 1 | 7 | 25 | 8 | 720 | 57 | 5 | 22 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4603 | 87 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 92 % |
| Inzerko.cz | 670 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 183 | 6 000 (168) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 169 | 14 900 (156) | - | 15 500 (13) | 4 % |
| iPhone 15 Pro | 128 | 165 | 13 000 (162) | - | 13 900 (3) | 7 % |
| iPhone 17 Pro Max | 256 | 152 | 25 500 (146) | - | 26 500 (6) | 4 % |
| iPhone 16 Pro Max | 256 | 147 | 18 500 (136) | - | 20 700 (11) | 12 % |
| iPhone 14 Pro | 128 | 143 | 10 000 (131) | - | 10 500 (12) | 5 % |
| iPhone 15 | 128 | 142 | 11 000 (138) | - | 10 845 (4) | 1 % |
| iPhone 16 Pro | 256 | 132 | 18 000 (127) | - | 19 299 (5) | 7 % |
| iPhone 16 Pro | 128 | 130 | 16 245 (128) | - | 15 000 (2) | 8 % |
| iPhone 17 Pro | 256 | 127 | 23 999 (121) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 114 | 19 500 (111) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 107 | 30 995 (106) | - | 33 500 (1) | 8 % |
| iPhone 14 | 128 | 106 | 7 990 (97) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 100 | 14 500 (92) | - | 16 500 (8) | 14 % |
| iPhone 13 Pro | 128 | 90 | 8 490 (83) | 8 300 (1) | 9 500 (6) | 14 % |
| Apple Watch | ? | 90 | 2 950 (70) | - | 4 500 (20) | 53 % |
| iPhone 16 | 128 | 86 | 14 990 (83) | - | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 70 | 10 000 (67) | - | 15 000 (3) | 50 % |
| iPhone 11 | 64 | 64 | 3 000 (54) | - | 2 700 (10) | 11 % |
| iPhone 13 mini | 128 | 63 | 6 800 (58) | - | 6 500 (5) | 5 % |
| iPhone 18 Pro Max | 256 | 63 | 34 500 (63) | - | - | - |
| iPhone 14 Pro Max | 128 | 56 | 11 000 (53) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 55 | 4 000 (48) | 4 500 (1) | 4 250 (6) | 12 % |
| iPhone 12 mini | 64 | 50 | 4 500 (49) | - | 5 500 (1) | 22 % |
| iPhone 11 | 128 | 48 | 3 400 (36) | - | 3 625 (12) | 7 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 452 | 23 999 |
| 2024 | 2 | 598 | 17 000 |
| 2023 | 3 | 737 | 13 500 |
| 2022 | 4 | 554 | 9 800 |
| 2021 | 5 | 535 | 7 000 |
| 2020 | 6 | 386 | 4 500 |
| 2019 | 7 | 196 | 3 594 |
| 2018 | 8 | 94 | 2 500 |
| 2017 | 9 | 28 | 3 300 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 153 | +8 % |
| new | 95 | +10 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1709 | 100 |
| Jihomoravský | 685 | 100 |
| Moravskoslezský | 504 | 104 |
| Středočeský | 437 | 97 |
| Jihočeský | 231 | 104 |
| Ústecký | 216 | 95 |
| Plzeňský | 170 | 100 |
| Olomoucký | 162 | 109 |
| Královéhradecký | 148 | 100 |
| Zlínský | 128 | 99 |
| Pardubický | 126 | 100 |
| Liberecký | 120 | 96 |
| Vysočina | 110 | 97 |
| Karlovarský | 49 | 97 |
| Neznámý | 25 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 10 994 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 16 400 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 16 400 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 745 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 16 400 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 16 400 | 12 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 190 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 16 400 | 13 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| Apple Watch Ultra 4 | 4 | 7.0 |
| iPhone SE 1 | 4 | 7.2 |
| iPhone 17 Air | 12 | 10.4 |
| iPhone 15 Plus | 26 | 10.5 |
| iPhone 16 Pro Max | 338 | 11.3 |
| iPhone 14 Plus | 29 | 11.4 |
| Apple Watch Ultra 3 | 21 | 12.4 |
| iPhone 17 | 199 | 12.4 |
| iPhone 17 Pro | 257 | 12.7 |
| iPhone 18 Pro | 248 | 13.0 |
| iPhone 16 Pro | 423 | 13.2 |
| iPhone 17 Pro Max | 338 | 13.4 |
| iPhone 13 | 332 | 14.2 |
| iPhone 16e | 44 | 14.4 |
| iPhone 15 Pro Max | 188 | 14.5 |
| iPhone 15 | 211 | 14.9 |
| iPhone XR | 60 | 15.0 |
| iPhone 16 Plus | 45 | 15.2 |
| Apple Watch Series 10 | 26 | 15.6 |
| iPhone 16 | 142 | 15.7 |
| iPhone 12 Pro | 70 | 15.8 |
| iPhone 15 Pro | 323 | 16.3 |
| iPhone 17e | 25 | 16.4 |
| iPhone 12 | 156 | 16.6 |
| iPhone 13 mini | 117 | 16.8 |
| iPad Air | 37 | 16.9 |
| iPhone 18 Pro Max | 142 | 17.1 |
| iPad Mini | 14 | 17.2 |
| iPhone 14 | 182 | 17.4 |
| iPhone 14 Pro Max | 117 | 17.4 |
| iPhone 12 Pro Max | 40 | 17.4 |
| iPad (10. gen) | 6 | 17.7 |
| Apple Watch Series 9 | 5 | 17.8 |
| iPhone 14 Pro | 224 | 17.9 |
| iPhone SE 2 | 107 | 17.9 |
| iPad | 10 | 18.6 |
| iPad (11. gen) | 16 | 19.0 |
| iPhone 12 mini | 94 | 19.0 |
| iPad (9. gen) | 10 | 19.3 |
| Apple Watch Series 11 | 7 | 19.6 |
| AirPods Pro | 12 | 20.0 |
| iPhone XS Max | 12 | 20.2 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPhone 13 Pro | 181 | 21.3 |
| iPad Pro 11 | 12 | 21.3 |
| iPhone 16 Promax | 3 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 13 Pro Max | 70 | 21.7 |
| iPhone 11 | 135 | 21.7 |
| iPhone SE 3 | 31 | 21.8 |
| iPhone SE | 14 | 22.1 |
| iPhone 11 Pro | 38 | 22.2 |
| AirPods 3 | 3 | 23.0 |
| AirPods Max | 7 | 23.3 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch SE | 32 | 26.0 |
| iPhone 11 Pro Max | 16 | 26.2 |
| iPhone 8 Plus | 6 | 28.7 |
| Apple Watch | 60 | 29.7 |
| iPhone X | 26 | 30.3 |
| iPhone 6 | 10 | 30.3 |
| iPhone XS | 25 | 30.7 |
| iPad (7. gen) | 7 | 31.3 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| Apple Watch Ultra 2 | 10 | 32.8 |
| iPhone 8 | 37 | 33.5 |
| iPhone 7 | 29 | 34.1 |
| iPad Pro 12.9 | 6 | 34.2 |
| iPad Pro | 5 | 37.2 |
| Apple Watch Series 8 | 5 | 41.6 |
| Apple Watch Ultra | 6 | 44.3 |
| AirPods Pro 2 | 8 | 44.6 |
| iPhone 5 | 3 | 46.7 |
| AirPods 4 | 3 | 50.3 |
