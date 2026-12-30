# Apple BI - report as of 2026-12-30

Active valid listings: **5360**, days of data: **28** (2026-11-30 - 2026-12-30)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 19031 | 13377 | 1936 | 142 | 62 | 53 | 977 | 254 | 479 | 23 | 1307 | 421 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1665 | 710 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4678 | 88 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 69 % |
| Inzerko.cz | 669 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 199 | 6 000 (186) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 179 | 12 999 (175) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 164 | 14 900 (151) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro Max | 256 | 150 | 18 000 (139) | - | 20 700 (11) | 15 % |
| iPhone 16 Pro | 128 | 150 | 16 000 (148) | - | 15 000 (2) | 7 % |
| iPhone 15 | 128 | 149 | 11 000 (145) | - | 10 845 (4) | 1 % |
| iPhone 14 Pro | 128 | 146 | 10 000 (134) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro | 256 | 135 | 17 900 (129) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 129 | 25 990 (123) | - | 26 500 (6) | 2 % |
| iPhone 17 Pro | 256 | 127 | 23 900 (121) | - | 27 500 (6) | 15 % |
| iPhone 14 | 128 | 116 | 7 900 (107) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 112 | 14 000 (104) | - | 16 500 (8) | 18 % |
| iPhone 17 | 256 | 108 | 19 500 (105) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 94 | 30 990 (93) | - | 33 500 (1) | 8 % |
| iPhone 13 Pro | 128 | 90 | 8 000 (85) | - | 9 500 (5) | 19 % |
| iPhone 16 | 128 | 87 | 14 990 (84) | - | 17 000 (3) | 13 % |
| Apple Watch | ? | 86 | 3 000 (66) | - | 4 500 (20) | 50 % |
| iPhone 13 mini | 128 | 68 | 6 590 (63) | - | 6 500 (5) | 1 % |
| iPhone 11 | 64 | 65 | 3 000 (56) | - | 2 500 (9) | 20 % |
| iPhone 14 Pro Max | 128 | 62 | 11 000 (59) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 61 | 4 000 (54) | 4 500 (1) | 4 250 (6) | 12 % |
| iPhone 14 Pro | 256 | 58 | 10 000 (55) | - | 15 000 (3) | 50 % |
| iPhone 12 mini | 64 | 52 | 4 500 (51) | - | 5 500 (1) | 22 % |
| iPhone 11 | 128 | 50 | 3 300 (38) | - | 3 625 (12) | 10 % |
| iPhone SE 2 | 64 | 50 | 2 100 (50) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 432 | 23 500 |
| 2024 | 2 | 635 | 16 999 |
| 2023 | 3 | 757 | 13 490 |
| 2022 | 4 | 577 | 9 500 |
| 2021 | 5 | 568 | 7 000 |
| 2020 | 6 | 402 | 4 499 |
| 2019 | 7 | 212 | 3 500 |
| 2018 | 8 | 91 | 2 500 |
| 2017 | 9 | 26 | 3 645 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 149 | +8 % |
| new | 95 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1710 | 100 |
| Jihomoravský | 695 | 100 |
| Moravskoslezský | 533 | 103 |
| Středočeský | 447 | 96 |
| Jihočeský | 248 | 103 |
| Ústecký | 214 | 95 |
| Plzeňský | 179 | 100 |
| Olomoucký | 163 | 108 |
| Královéhradecký | 158 | 100 |
| Zlínský | 136 | 100 |
| Pardubický | 132 | 100 |
| Liberecký | 131 | 95 |
| Vysočina | 110 | 98 |
| Karlovarský | 61 | 99 |
| Neznámý | 20 | 92 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 490 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 244 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 800 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 249 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 244 | 9 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 800 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 244 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 244 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 250 | 11 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 325 | 12 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 244 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 244 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPad Pro | ? | Bazoš.cz | Pardubický | 999 | 7 500 | 13 % | [link](https://pc.bazos.cz/inzerat/228313817/apple-ipad-pro-smart-keyboard-97.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 250 | 14 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| iPhone SE 1 | 6 | 6.2 |
| Apple Watch Ultra 4 | 6 | 7.2 |
| iPad Pro 13 | 4 | 10.0 |
| iPhone 16 Pro Max | 422 | 12.1 |
| iPhone 18 Pro | 316 | 12.8 |
| Apple Watch Ultra 3 | 25 | 13.3 |
| iPhone 17 Pro | 321 | 13.6 |
| iPhone 17 Pro Max | 429 | 13.7 |
| iPhone 16 Pro | 502 | 13.8 |
| iPhone 16 Plus | 53 | 14.0 |
| iPhone 14 Plus | 35 | 14.0 |
| iPhone 15 Plus | 39 | 14.0 |
| iPhone 17 | 248 | 14.0 |
| iPad (10. gen) | 9 | 14.4 |
| iPhone 13 | 418 | 15.2 |
| iPhone 16e | 59 | 15.2 |
| iPhone 15 | 256 | 15.2 |
| Apple Watch Series 10 | 31 | 15.8 |
| iPhone 16 | 184 | 15.8 |
| iPhone 18 Pro Max | 192 | 16.1 |
| iPhone XR | 78 | 16.4 |
| iPhone 15 Pro | 402 | 16.6 |
| iPhone 13 mini | 153 | 16.8 |
| iPhone 14 Pro Max | 145 | 17.0 |
| iPhone 15 Pro Max | 258 | 17.1 |
| iPhone 14 | 227 | 17.2 |
| iPhone 17 Air | 18 | 17.8 |
| iPhone SE 2 | 133 | 18.0 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone 12 Pro | 92 | 18.1 |
| iPhone 17e | 30 | 18.1 |
| iPhone 12 | 205 | 18.2 |
| iPhone 14 Pro | 302 | 18.4 |
| iPhone XS Max | 15 | 18.9 |
| iPad (9. gen) | 13 | 19.2 |
| iPad Pro 11 | 14 | 19.9 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPad | 14 | 20.4 |
| AirPods Max | 9 | 20.6 |
| iPhone 12 Pro Max | 50 | 20.8 |
| iPad Air | 48 | 21.0 |
| iPhone 12 mini | 125 | 21.3 |
| iPhone 16 Promax | 6 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 11 | 181 | 21.4 |
| iPhone 13 Pro Max | 83 | 22.0 |
| iPhone 13 Pro | 230 | 22.5 |
| iPhone SE 3 | 43 | 22.8 |
| Apple Watch SE | 42 | 23.1 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 9 | 9 | 23.7 |
| iPhone 5 | 7 | 23.7 |
| iPhone SE | 28 | 23.8 |
| iPad Mini | 17 | 23.9 |
| iPhone 11 Pro | 46 | 24.9 |
| iPad (5. gen) | 3 | 25.0 |
| Apple Watch Ultra 1 | 9 | 25.3 |
| iPad (8. gen) | 4 | 26.2 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPad (7. gen) | 8 | 27.6 |
| AirPods Pro | 17 | 27.9 |
| iPhone 6 | 11 | 28.7 |
| Apple Watch | 73 | 30.8 |
| Apple Watch Series 11 | 13 | 31.9 |
| iPhone 8 | 51 | 32.3 |
| AirPods 3 | 4 | 32.5 |
| iPhone XS | 33 | 32.5 |
| Apple Watch Ultra 2 | 15 | 33.0 |
| iPhone X | 35 | 33.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| iPhone 8 Plus | 12 | 35.2 |
| Apple Watch Series 8 | 6 | 35.5 |
| AirPods Pro 2 | 11 | 35.7 |
| iPad Pro | 7 | 35.9 |
| iPhone 7 | 35 | 36.6 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods 4 | 3 | 50.3 |
