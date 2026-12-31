# Apple BI - report as of 2026-12-31

Active valid listings: **5357**, days of data: **29** (2026-11-30 - 2026-12-31)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 19377 | 13630 | 1956 | 144 | 63 | 53 | 986 | 256 | 489 | 23 | 1348 | 429 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1665 | 710 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4676 | 88 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 69 % |
| Inzerko.cz | 668 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 200 | 6 000 (187) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 173 | 13 000 (169) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 164 | 14 900 (151) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro | 128 | 155 | 16 000 (153) | - | 15 000 (2) | 7 % |
| iPhone 15 | 128 | 150 | 11 000 (146) | - | 10 845 (4) | 1 % |
| iPhone 16 Pro Max | 256 | 148 | 18 500 (137) | - | 20 700 (11) | 12 % |
| iPhone 14 Pro | 128 | 147 | 10 000 (135) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro | 256 | 135 | 18 000 (129) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 130 | 25 990 (124) | - | 26 500 (6) | 2 % |
| iPhone 17 Pro | 256 | 128 | 23 900 (122) | - | 27 500 (6) | 15 % |
| iPhone 14 | 128 | 114 | 7 900 (105) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 112 | 14 245 (104) | - | 16 500 (8) | 16 % |
| iPhone 17 | 256 | 106 | 19 500 (103) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 96 | 30 990 (95) | - | 33 500 (1) | 8 % |
| iPhone 16 | 128 | 90 | 14 990 (87) | - | 17 000 (3) | 13 % |
| iPhone 13 Pro | 128 | 85 | 8 245 (80) | - | 9 500 (5) | 15 % |
| Apple Watch | ? | 83 | 2 900 (63) | - | 4 500 (20) | 55 % |
| iPhone 13 mini | 128 | 70 | 6 500 (65) | - | 6 500 (5) | 0 % |
| iPhone 14 Pro | 256 | 64 | 10 000 (61) | - | 15 000 (3) | 50 % |
| iPhone 11 | 64 | 63 | 3 000 (54) | - | 2 500 (9) | 20 % |
| iPhone 12 | 64 | 61 | 4 000 (54) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 14 Pro Max | 128 | 58 | 11 000 (55) | - | 13 000 (3) | 18 % |
| iPhone 12 mini | 64 | 54 | 4 500 (53) | - | 5 500 (1) | 22 % |
| iPhone 11 | 128 | 52 | 3 200 (40) | - | 3 625 (12) | 13 % |
| iPhone 18 Pro Max | 256 | 49 | 34 500 (49) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 429 | 23 900 |
| 2024 | 2 | 641 | 17 000 |
| 2023 | 3 | 750 | 13 500 |
| 2022 | 4 | 579 | 9 500 |
| 2021 | 5 | 565 | 7 000 |
| 2020 | 6 | 406 | 4 499 |
| 2019 | 7 | 210 | 3 500 |
| 2018 | 8 | 91 | 2 500 |
| 2017 | 9 | 27 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 144 | +8 % |
| new | 93 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1701 | 100 |
| Jihomoravský | 695 | 100 |
| Moravskoslezský | 541 | 103 |
| Středočeský | 445 | 95 |
| Jihočeský | 239 | 103 |
| Ústecký | 218 | 95 |
| Plzeňský | 176 | 100 |
| Olomoucký | 161 | 108 |
| Královéhradecký | 158 | 100 |
| Zlínský | 138 | 100 |
| Pardubický | 133 | 99 |
| Liberecký | 133 | 96 |
| Vysočina | 113 | 97 |
| Karlovarský | 63 | 97 |
| Neznámý | 20 | 92 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 000 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 256 | Bazoš.cz | Jihomoravský | 1 400 | 16 990 | 8 % | [link](https://pc.bazos.cz/inzerat/228338820/ipad-air-4-256gb-cellular.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 000 | 9 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 700 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 000 | 10 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 000 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 100 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 500 | 13 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 000 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Pro | ? | Bazoš.cz | Pardubický | 999 | 7 500 | 13 % | [link](https://pc.bazos.cz/inzerat/228313817/apple-ipad-pro-smart-keyboard-97.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 7 | 6.4 |
| iPhone 16 Pro Max | 438 | 12.4 |
| iPhone 18 Pro | 325 | 12.9 |
| iPhone SE 1 | 7 | 13.0 |
| iPhone 15 Plus | 44 | 13.1 |
| Apple Watch Ultra 3 | 25 | 13.3 |
| iPhone 17 Pro | 334 | 13.4 |
| iPad Air (5. gen) | 5 | 13.6 |
| iPhone 16 Pro | 516 | 13.7 |
| iPhone 16 Plus | 56 | 13.7 |
| iPhone 17 Pro Max | 435 | 13.8 |
| iPhone 14 Plus | 35 | 14.0 |
| iPhone 17 | 258 | 14.1 |
| iPhone 16e | 64 | 14.2 |
| iPad (10. gen) | 9 | 14.4 |
| iPhone 13 | 431 | 15.3 |
| Apple Watch Series 10 | 32 | 15.4 |
| iPhone 15 | 260 | 15.4 |
| iPhone 16 | 185 | 15.8 |
| iPad Pro 13 | 6 | 15.8 |
| iPhone 18 Pro Max | 198 | 16.1 |
| iPhone XR | 80 | 16.2 |
| iPhone 15 Pro | 412 | 16.7 |
| iPhone 14 | 230 | 17.0 |
| iPhone 14 Pro Max | 155 | 17.3 |
| iPhone 15 Pro Max | 269 | 17.3 |
| iPhone 17e | 31 | 17.6 |
| iPhone 13 mini | 160 | 17.7 |
| iPhone 17 Air | 18 | 17.8 |
| iPad (9. gen) | 14 | 18.0 |
| iPhone 12 Pro | 95 | 18.0 |
| iPhone SE 2 | 138 | 18.0 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone XS Max | 16 | 18.1 |
| iPhone 12 | 209 | 18.2 |
| iPhone 14 Pro | 306 | 18.3 |
| iPad Pro 11 | 14 | 19.9 |
| iPad | 14 | 20.4 |
| AirPods Max | 9 | 20.6 |
| iPhone 12 Pro Max | 50 | 20.8 |
| iPad Air | 48 | 21.0 |
| iPhone 11 | 184 | 21.2 |
| iPhone 16 Promax | 6 | 21.3 |
| iPhone 12 mini | 129 | 21.8 |
| iPhone 13 Pro Max | 83 | 22.0 |
| iPhone 13 Pro | 239 | 22.4 |
| Apple Watch Series 9 | 10 | 22.8 |
| Apple Watch SE | 42 | 23.1 |
| iPhone SE 3 | 45 | 23.1 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone 11 Pro | 48 | 23.9 |
| iPad Mini | 17 | 23.9 |
| iPhone SE | 30 | 24.3 |
| iPhone 7 Plus | 13 | 24.4 |
| iPad (5. gen) | 3 | 25.0 |
| Apple Watch Ultra 1 | 9 | 25.3 |
| Apple Watch Series 7 | 7 | 26.1 |
| iPad (8. gen) | 4 | 26.2 |
| AirPods Pro | 18 | 26.4 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPad (7. gen) | 8 | 27.6 |
| iPhone 5 | 8 | 28.4 |
| iPhone 6 | 11 | 28.7 |
| Apple Watch | 76 | 30.4 |
| Apple Watch Series 11 | 15 | 31.8 |
| iPad Pro 12.9 | 8 | 31.9 |
| AirPods 3 | 4 | 32.5 |
| iPhone 8 | 52 | 32.5 |
| iPhone XS | 33 | 32.5 |
| Apple Watch Ultra 2 | 16 | 32.9 |
| iPhone X | 35 | 33.0 |
| Apple Watch Ultra | 8 | 33.8 |
| AirPods Pro 2 | 12 | 34.5 |
| iPhone 8 Plus | 12 | 35.2 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPad Pro | 7 | 35.9 |
| iPhone 7 | 36 | 37.3 |
| AirPods 4 | 3 | 50.3 |
