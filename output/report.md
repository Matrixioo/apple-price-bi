# Apple BI - report as of 2026-12-27

Active valid listings: **5302**, days of data: **25** (2026-11-30 - 2026-12-27)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 17776 | 12480 | 1864 | 125 | 59 | 46 | 934 | 229 | 438 | 23 | 1178 | 400 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1664 | 709 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4615 | 88 % | 100 % | 49 % | 44 % |
| Hyperinzerce.cz | 14 | 71 % | 43 % | 36 % | 71 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 188 | 6 000 (174) | 3 300 (1) | 4 800 (13) | 82 % |
| iPhone 15 Pro Max | 256 | 173 | 14 900 (160) | - | 15 500 (13) | 4 % |
| iPhone 15 Pro | 128 | 167 | 13 000 (163) | - | 13 450 (4) | 3 % |
| iPhone 16 Pro Max | 256 | 144 | 18 490 (133) | - | 20 700 (11) | 12 % |
| iPhone 16 Pro | 128 | 142 | 16 000 (140) | - | 15 000 (2) | 7 % |
| iPhone 14 Pro | 128 | 140 | 10 490 (128) | - | 10 500 (12) | 0 % |
| iPhone 16 Pro | 256 | 139 | 17 990 (133) | - | 18 650 (6) | 4 % |
| iPhone 15 | 128 | 139 | 11 490 (135) | - | 10 845 (4) | 6 % |
| iPhone 17 Pro Max | 256 | 137 | 25 500 (131) | - | 26 500 (6) | 4 % |
| iPhone 17 Pro | 256 | 116 | 23 999 (110) | - | 27 500 (6) | 15 % |
| iPhone 15 Pro | 256 | 111 | 14 400 (103) | - | 16 500 (8) | 15 % |
| iPhone 14 | 128 | 110 | 7 900 (101) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 109 | 19 500 (106) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 98 | 30 990 (97) | - | 33 500 (1) | 8 % |
| iPhone 13 Pro | 128 | 93 | 8 000 (87) | - | 9 500 (6) | 19 % |
| Apple Watch | ? | 84 | 2 950 (64) | - | 4 500 (20) | 53 % |
| iPhone 16 | 128 | 83 | 14 990 (80) | - | 17 000 (3) | 13 % |
| iPhone 13 mini | 128 | 67 | 6 694 (62) | - | 6 500 (5) | 3 % |
| iPhone 11 | 64 | 63 | 3 000 (53) | - | 2 700 (10) | 11 % |
| iPhone 14 Pro Max | 128 | 63 | 10 994 (60) | - | 13 000 (3) | 18 % |
| iPhone 14 Pro | 256 | 60 | 10 000 (57) | - | 15 000 (3) | 50 % |
| iPhone 12 | 64 | 60 | 3 999 (53) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 18 Pro Max | 256 | 55 | 34 500 (55) | - | - | - |
| iPhone 11 | 128 | 51 | 3 400 (39) | - | 3 625 (12) | 7 % |
| iPhone SE 2 | 64 | 49 | 2 200 (49) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 431 | 23 900 |
| 2024 | 2 | 620 | 17 000 |
| 2023 | 3 | 749 | 13 500 |
| 2022 | 4 | 563 | 9 500 |
| 2021 | 5 | 551 | 7 000 |
| 2020 | 6 | 396 | 4 500 |
| 2019 | 7 | 208 | 3 500 |
| 2018 | 8 | 91 | 2 500 |
| 2017 | 9 | 26 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 153 | +8 % |
| new | 93 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1712 | 100 |
| Jihomoravský | 680 | 100 |
| Moravskoslezský | 514 | 103 |
| Středočeský | 441 | 96 |
| Jihočeský | 238 | 102 |
| Ústecký | 213 | 95 |
| Plzeňský | 177 | 100 |
| Olomoucký | 158 | 106 |
| Královéhradecký | 155 | 100 |
| Pardubický | 128 | 100 |
| Zlínský | 128 | 100 |
| Liberecký | 119 | 96 |
| Vysočina | 109 | 97 |
| Karlovarský | 62 | 100 |
| Neznámý | 21 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 16 400 | 5 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 24 750 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 16 400 | 8 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 490 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 16 400 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 16 400 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 000 | 10 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 16 400 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 16 400 | 12 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 190 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 4 | 7.0 |
| iPhone SE 1 | 5 | 7.0 |
| iPhone 17 Air | 14 | 11.1 |
| iPhone 14 Plus | 32 | 11.4 |
| iPhone 16 Pro Max | 381 | 11.8 |
| iPad Pro 13 | 3 | 13.0 |
| iPhone 18 Pro | 283 | 13.0 |
| iPhone 16 Promax | 5 | 13.4 |
| Apple Watch Ultra 3 | 24 | 13.8 |
| iPhone 16 Pro | 465 | 13.8 |
| iPhone 17 Pro | 301 | 13.8 |
| iPad (10. gen) | 8 | 13.9 |
| iPhone 17 Pro Max | 391 | 13.9 |
| iPhone 17 | 224 | 13.9 |
| iPhone 15 | 239 | 15.0 |
| iPhone 16 Plus | 46 | 15.2 |
| iPhone 13 | 369 | 15.2 |
| iPhone 16e | 53 | 15.3 |
| iPhone 15 Plus | 33 | 15.3 |
| iPhone 15 Pro Max | 224 | 15.8 |
| iPhone 16 | 172 | 16.0 |
| Apple Watch Series 10 | 30 | 16.2 |
| iPhone 18 Pro Max | 169 | 16.3 |
| iPhone XR | 68 | 16.4 |
| iPhone 15 Pro | 358 | 16.7 |
| iPhone 14 Pro Max | 129 | 17.4 |
| iPhone 12 Pro | 81 | 17.6 |
| iPhone 12 | 178 | 17.7 |
| iPhone SE 2 | 121 | 17.7 |
| iPhone 14 | 206 | 17.9 |
| iPhone 13 mini | 134 | 18.2 |
| iPhone 17e | 27 | 18.5 |
| iPhone 14 Pro | 277 | 18.9 |
| iPad | 12 | 19.0 |
| iPad (11. gen) | 16 | 19.0 |
| iPhone XS Max | 13 | 19.2 |
| iPad Air | 42 | 19.2 |
| iPad Mini | 15 | 19.2 |
| iPad (8. gen) | 3 | 19.3 |
| iPhone 12 Pro Max | 46 | 19.8 |
| iPad Pro 11 | 13 | 20.1 |
| iPad (9. gen) | 11 | 20.1 |
| iPhone SE | 22 | 20.1 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPhone 12 mini | 110 | 20.9 |
| iPhone 7 Plus | 12 | 21.3 |
| Apple Watch Series 9 | 7 | 21.6 |
| iPhone 11 | 158 | 21.7 |
| AirPods Max | 8 | 21.8 |
| iPhone 13 Pro Max | 77 | 22.4 |
| iPhone 13 Pro | 211 | 22.6 |
| Apple Watch SE | 39 | 22.6 |
| iPhone SE 3 | 34 | 23.0 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone 11 Pro | 41 | 23.8 |
| AirPods Pro | 15 | 24.3 |
| iPad (5. gen) | 3 | 25.0 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPhone 5 | 6 | 27.3 |
| iPhone 6 | 11 | 28.7 |
| iPhone 8 Plus | 8 | 29.8 |
| Apple Watch | 69 | 30.6 |
| iPhone X | 30 | 30.7 |
| iPad (7. gen) | 7 | 31.3 |
| iPhone XS | 30 | 31.6 |
| iPad Pro | 6 | 31.7 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| Apple Watch Series 11 | 12 | 33.9 |
| Apple Watch Ultra 2 | 13 | 34.7 |
| iPhone 8 | 44 | 35.5 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPhone 7 | 32 | 36.6 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 9 | 41.9 |
| AirPods 4 | 3 | 50.3 |
