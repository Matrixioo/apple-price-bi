# Apple BI - report as of 2026-12-25

Active valid listings: **5297**, days of data: **23** (2026-11-30 - 2026-12-25)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 17080 | 11986 | 1806 | 123 | 55 | 42 | 918 | 210 | 419 | 20 | 1114 | 387 | 70 % |
| Hyperinzerce.cz | 31 | 19 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 61 % |
| Inzerko.cz | 1662 | 708 | 105 | 4 | 1 | 7 | 25 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4610 | 88 % | 100 % | 49 % | 44 % |
| Hyperinzerce.cz | 14 | 71 % | 43 % | 36 % | 86 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 3 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 185 | 6 000 (170) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 172 | 14 900 (159) | - | 15 500 (13) | 4 % |
| iPhone 15 Pro | 128 | 163 | 13 370 (160) | - | 13 900 (3) | 4 % |
| iPhone 14 Pro | 128 | 145 | 10 490 (133) | - | 10 500 (12) | 0 % |
| iPhone 17 Pro Max | 256 | 145 | 25 500 (139) | - | 26 500 (6) | 4 % |
| iPhone 16 Pro Max | 256 | 142 | 18 500 (131) | - | 20 700 (11) | 12 % |
| iPhone 16 Pro | 128 | 139 | 16 000 (137) | - | 15 000 (2) | 7 % |
| iPhone 16 Pro | 256 | 137 | 17 900 (131) | - | 18 650 (6) | 4 % |
| iPhone 15 | 128 | 135 | 11 490 (131) | - | 10 845 (4) | 6 % |
| iPhone 17 Pro | 256 | 122 | 23 990 (116) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 115 | 19 500 (112) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 14 | 128 | 114 | 7 900 (105) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 15 Pro | 256 | 105 | 14 499 (97) | - | 16 500 (8) | 14 % |
| iPhone 18 Pro | 256 | 100 | 31 490 (99) | - | 33 500 (1) | 6 % |
| iPhone 13 Pro | 128 | 90 | 8 490 (83) | 8 000 (1) | 9 500 (6) | 19 % |
| Apple Watch | ? | 88 | 2 850 (68) | - | 4 500 (20) | 58 % |
| iPhone 16 | 128 | 88 | 14 900 (85) | - | 17 000 (3) | 14 % |
| iPhone 14 Pro | 256 | 65 | 10 000 (62) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 64 | 6 799 (59) | - | 6 500 (5) | 5 % |
| iPhone 11 | 64 | 62 | 3 000 (52) | - | 2 700 (10) | 11 % |
| iPhone 14 Pro Max | 128 | 62 | 10 999 (59) | - | 13 000 (3) | 18 % |
| iPhone 18 Pro Max | 256 | 56 | 34 500 (56) | - | - | - |
| iPhone 12 | 64 | 53 | 4 000 (46) | 4 500 (1) | 4 250 (6) | 12 % |
| iPhone 11 | 128 | 49 | 3 400 (37) | - | 3 625 (12) | 7 % |
| iPhone SE 2 | 64 | 48 | 2 225 (48) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 452 | 23 990 |
| 2024 | 2 | 614 | 17 000 |
| 2023 | 3 | 739 | 13 500 |
| 2022 | 4 | 566 | 9 600 |
| 2021 | 5 | 540 | 7 000 |
| 2020 | 6 | 387 | 4 500 |
| 2019 | 7 | 203 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 28 | 3 300 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 154 | +8 % |
| new | 94 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1730 | 100 |
| Jihomoravský | 671 | 100 |
| Moravskoslezský | 505 | 103 |
| Středočeský | 443 | 96 |
| Jihočeský | 228 | 103 |
| Ústecký | 210 | 95 |
| Plzeňský | 173 | 100 |
| Olomoucký | 158 | 108 |
| Královéhradecký | 150 | 99 |
| Zlínský | 130 | 99 |
| Pardubický | 127 | 100 |
| Liberecký | 116 | 95 |
| Vysočina | 108 | 97 |
| Karlovarský | 54 | 100 |
| Neznámý | 21 | 86 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 000 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 10 994 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 000 | 9 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 490 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 000 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 000 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 745 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 050 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 050 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 095 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 000 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 4 | 7.0 |
| iPhone SE 1 | 5 | 7.0 |
| iPhone 15 Plus | 29 | 10.5 |
| iPhone 14 Plus | 31 | 10.9 |
| iPhone 16 Pro Max | 361 | 11.3 |
| iPhone 17 Air | 13 | 11.5 |
| iPhone 17 | 212 | 13.1 |
| iPhone 18 Pro | 269 | 13.1 |
| iPhone 16 Pro | 441 | 13.3 |
| iPhone 17 Pro | 282 | 13.3 |
| iPhone 16 Promax | 5 | 13.4 |
| iPhone 17 Pro Max | 366 | 13.6 |
| Apple Watch Ultra 3 | 22 | 14.6 |
| iPhone 15 Pro Max | 207 | 14.7 |
| iPhone 15 | 227 | 14.8 |
| iPhone 13 | 345 | 14.8 |
| iPhone XR | 62 | 15.0 |
| iPhone 16 | 150 | 15.1 |
| iPhone 16 Plus | 46 | 15.2 |
| iPhone 16e | 49 | 15.6 |
| Apple Watch Series 10 | 27 | 16.0 |
| iPhone 15 Pro | 338 | 16.0 |
| iPhone 17e | 25 | 16.4 |
| iPhone 18 Pro Max | 156 | 16.6 |
| iPhone 12 Pro | 74 | 17.1 |
| iPhone 13 mini | 126 | 17.1 |
| iPhone 14 Pro Max | 120 | 17.1 |
| iPad Mini | 14 | 17.2 |
| iPhone 14 | 189 | 17.2 |
| iPhone 12 | 171 | 17.6 |
| iPhone SE 2 | 113 | 17.6 |
| iPad (10. gen) | 6 | 17.7 |
| iPhone 14 Pro | 246 | 18.0 |
| iPhone SE | 20 | 18.4 |
| iPhone 12 Pro Max | 42 | 18.7 |
| iPad (11. gen) | 16 | 19.0 |
| iPhone XS Max | 13 | 19.2 |
| iPad (8. gen) | 3 | 19.3 |
| iPad Air | 41 | 19.4 |
| iPad (9. gen) | 10 | 19.7 |
| iPhone 12 mini | 105 | 20.2 |
| iPad | 11 | 20.2 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPhone 13 Pro Max | 73 | 21.1 |
| iPhone 11 | 147 | 21.2 |
| iPhone 13 Pro | 194 | 21.3 |
| iPad Pro 11 | 12 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| AirPods Max | 8 | 21.8 |
| iPhone 11 Pro | 38 | 22.2 |
| iPhone SE 3 | 32 | 22.5 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch SE | 34 | 25.0 |
| Apple Watch Series 9 | 6 | 25.0 |
| AirPods Pro | 14 | 25.9 |
| iPhone 11 Pro Max | 18 | 26.9 |
| iPhone 8 Plus | 8 | 29.8 |
| iPhone 6 | 10 | 30.3 |
| Apple Watch | 64 | 30.3 |
| iPhone X | 28 | 30.5 |
| iPhone XS | 29 | 30.6 |
| iPad (7. gen) | 7 | 31.3 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| Apple Watch Series 11 | 12 | 33.9 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPhone 8 | 42 | 35.5 |
| iPhone 7 | 31 | 35.8 |
| iPad Pro | 5 | 37.2 |
| iPhone 5 | 4 | 37.2 |
| Apple Watch Ultra 2 | 12 | 37.5 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 8 | 44.6 |
| AirPods 4 | 3 | 50.3 |
