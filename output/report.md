# Apple BI - report as of 2026-12-22

Active valid listings: **5282**, days of data: **20** (2026-11-30 - 2026-12-22)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 16047 | 11214 | 1743 | 120 | 52 | 37 | 869 | 201 | 397 | 20 | 1029 | 365 | 70 % |
| Hyperinzerce.cz | 30 | 18 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 60 % |
| Inzerko.cz | 1657 | 703 | 105 | 4 | 1 | 7 | 25 | 8 | 720 | 57 | 5 | 22 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4596 | 87 % | 100 % | 49 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 92 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 182 | 6 000 (167) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 163 | 14 990 (150) | - | 15 500 (13) | 3 % |
| iPhone 15 Pro | 128 | 162 | 13 000 (159) | - | 13 900 (3) | 7 % |
| iPhone 17 Pro Max | 256 | 150 | 25 699 (144) | - | 26 500 (6) | 3 % |
| iPhone 16 Pro Max | 256 | 147 | 18 945 (136) | - | 20 700 (11) | 9 % |
| iPhone 14 Pro | 128 | 143 | 10 000 (131) | - | 10 500 (12) | 5 % |
| iPhone 15 | 128 | 133 | 10 999 (129) | - | 10 845 (4) | 1 % |
| iPhone 17 Pro | 256 | 129 | 23 999 (123) | - | 27 500 (6) | 15 % |
| iPhone 16 Pro | 256 | 127 | 18 000 (122) | - | 19 299 (5) | 7 % |
| iPhone 16 Pro | 128 | 124 | 16 495 (122) | - | 15 000 (2) | 10 % |
| iPhone 17 | 256 | 114 | 19 500 (111) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 14 | 128 | 113 | 7 970 (104) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 18 Pro | 256 | 110 | 31 000 (109) | - | 33 500 (1) | 8 % |
| iPhone 15 Pro | 256 | 106 | 14 490 (98) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 89 | 3 000 (69) | - | 4 500 (20) | 50 % |
| iPhone 13 Pro | 128 | 86 | 8 500 (79) | 8 300 (1) | 9 500 (6) | 14 % |
| iPhone 16 | 128 | 85 | 14 990 (82) | - | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 72 | 10 000 (69) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 67 | 6 694 (62) | - | 6 500 (5) | 3 % |
| iPhone 11 | 64 | 65 | 3 000 (55) | - | 2 700 (10) | 11 % |
| iPhone 18 Pro Max | 256 | 61 | 34 500 (61) | - | - | - |
| iPhone 14 Pro Max | 128 | 57 | 11 000 (54) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 56 | 3 999 (49) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 12 mini | 64 | 51 | 4 100 (50) | - | 5 500 (1) | 34 % |
| iPhone SE 2 | 64 | 50 | 2 250 (49) | - | 2 190 (1) | 3 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 444 | 23 999 |
| 2024 | 2 | 587 | 17 000 |
| 2023 | 3 | 723 | 13 500 |
| 2022 | 4 | 562 | 9 775 |
| 2021 | 5 | 541 | 7 000 |
| 2020 | 6 | 398 | 4 499 |
| 2019 | 7 | 199 | 3 500 |
| 2018 | 8 | 96 | 2 495 |
| 2017 | 9 | 28 | 3 000 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 155 | +8 % |
| new | 93 | +10 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1692 | 100 |
| Jihomoravský | 669 | 100 |
| Moravskoslezský | 520 | 104 |
| Středočeský | 444 | 96 |
| Jihočeský | 229 | 105 |
| Ústecký | 221 | 95 |
| Plzeňský | 168 | 100 |
| Olomoucký | 161 | 109 |
| Královéhradecký | 152 | 100 |
| Zlínský | 140 | 100 |
| Pardubický | 132 | 99 |
| Liberecký | 120 | 97 |
| Vysočina | 105 | 97 |
| Karlovarský | 49 | 99 |
| Neznámý | 26 | 89 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 999 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 10 994 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 10 999 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 700 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 7 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 500 | 11 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 594 | 12 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 950 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 950 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 950 | 14 % | [link](https://pc.bazos.cz/inzerat/227881573/prodam-apple-ipad-air-2-128-gb.php) |
| AirPods Max | ? | Bazoš.cz | Plzeňský | 850 | 6 000 | 14 % | [link](https://mobil.bazos.cz/inzerat/225868788/airpods-max.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone SE 1 | 4 | 7.2 |
| Apple Watch Ultra 4 | 3 | 8.7 |
| iPhone 17 Air | 12 | 10.4 |
| iPhone 15 Plus | 25 | 10.8 |
| iPhone 16 Pro Max | 322 | 11.3 |
| iPhone 14 Plus | 29 | 11.4 |
| iPhone 17 | 187 | 12.7 |
| iPhone 17 Pro | 238 | 12.7 |
| Apple Watch Ultra 3 | 20 | 12.8 |
| iPhone 18 Pro | 233 | 13.1 |
| iPhone 16 Pro | 406 | 13.4 |
| iPhone 17 Pro Max | 319 | 13.7 |
| iPhone 13 | 319 | 13.9 |
| iPhone 15 Pro Max | 181 | 14.6 |
| iPhone 16e | 45 | 15.2 |
| iPhone 16 Plus | 44 | 15.2 |
| iPhone 15 | 202 | 15.2 |
| iPhone XR | 58 | 15.4 |
| Apple Watch Series 10 | 25 | 16.1 |
| iPhone 16 | 137 | 16.1 |
| iPhone 12 Pro | 66 | 16.1 |
| iPhone 15 Pro | 310 | 16.5 |
| iPhone 12 | 146 | 16.6 |
| iPhone 13 mini | 110 | 16.7 |
| iPhone 17e | 24 | 16.8 |
| iPad Air | 32 | 17.3 |
| Apple Watch Series 11 | 6 | 17.3 |
| iPhone 14 | 172 | 17.4 |
| iPhone 18 Pro Max | 137 | 17.5 |
| iPhone 14 Pro Max | 109 | 17.8 |
| Apple Watch Series 9 | 5 | 17.8 |
| iPhone 12 Pro Max | 39 | 17.8 |
| iPad Mini | 13 | 17.9 |
| iPhone 14 Pro | 212 | 18.2 |
| iPad | 10 | 18.6 |
| iPhone SE 2 | 99 | 18.6 |
| iPad (11. gen) | 16 | 19.0 |
| iPad (10. gen) | 5 | 19.2 |
| iPhone 12 mini | 87 | 19.3 |
| iPad (9. gen) | 10 | 19.3 |
| AirPods Pro | 12 | 20.0 |
| iPhone XS Max | 11 | 20.4 |
| iPhone 11 Pro | 36 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone SE 3 | 31 | 21.8 |
| iPhone 13 Pro | 175 | 21.9 |
| iPhone 11 | 128 | 22.0 |
| iPhone 13 Pro Max | 65 | 22.0 |
| iPhone SE | 14 | 22.1 |
| iPad Pro 11 | 11 | 22.6 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch Series 7 | 5 | 23.4 |
| iPhone 11 Pro Max | 15 | 26.1 |
| AirPods Max | 6 | 26.5 |
| Apple Watch SE | 29 | 27.3 |
| Apple Watch | 58 | 29.8 |
| iPhone 6 | 9 | 30.9 |
| iPad (7. gen) | 7 | 31.3 |
| iPad Pro | 4 | 31.5 |
| iPhone 8 Plus | 7 | 31.7 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPhone 8 | 36 | 32.8 |
| Apple Watch Ultra 2 | 10 | 32.8 |
| iPhone X | 23 | 33.1 |
| iPhone 7 | 28 | 33.6 |
| iPhone XS | 21 | 34.0 |
| iPad Pro 12.9 | 6 | 34.2 |
| Apple Watch Series 8 | 5 | 41.6 |
| Apple Watch Ultra | 6 | 44.3 |
| AirPods Pro 2 | 8 | 44.6 |
| iPhone 5 | 3 | 46.7 |
| AirPods 4 | 3 | 50.3 |
