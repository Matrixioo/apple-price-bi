# Apple BI - report as of 2026-12-26

Active valid listings: **5313**, days of data: **24** (2026-11-30 - 2026-12-26)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 17412 | 12231 | 1831 | 125 | 60 | 45 | 923 | 222 | 428 | 21 | 1134 | 392 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1664 | 709 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4626 | 88 % | 100 % | 49 % | 44 % |
| Hyperinzerce.cz | 14 | 71 % | 43 % | 36 % | 71 % |
| Inzerko.cz | 673 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 186 | 6 000 (172) | 3 300 (1) | 4 800 (13) | 82 % |
| iPhone 15 Pro Max | 256 | 172 | 14 900 (159) | - | 15 500 (13) | 4 % |
| iPhone 15 Pro | 128 | 166 | 13 370 (162) | - | 13 450 (4) | 1 % |
| iPhone 14 Pro | 128 | 145 | 10 000 (133) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro | 128 | 143 | 16 000 (141) | - | 15 000 (2) | 7 % |
| iPhone 17 Pro Max | 256 | 143 | 25 490 (137) | - | 26 500 (6) | 4 % |
| iPhone 16 Pro Max | 256 | 141 | 18 500 (130) | - | 20 700 (11) | 12 % |
| iPhone 16 Pro | 256 | 136 | 17 995 (130) | - | 18 650 (6) | 4 % |
| iPhone 15 | 128 | 134 | 11 490 (130) | - | 10 845 (4) | 6 % |
| iPhone 17 Pro | 256 | 118 | 23 999 (112) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 114 | 19 500 (111) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 15 Pro | 256 | 113 | 14 490 (105) | - | 16 500 (8) | 14 % |
| iPhone 14 | 128 | 110 | 7 950 (101) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 18 Pro | 256 | 99 | 31 000 (98) | - | 33 500 (1) | 8 % |
| iPhone 13 Pro | 128 | 88 | 8 500 (82) | - | 9 500 (6) | 12 % |
| iPhone 16 | 128 | 87 | 14 945 (84) | - | 17 000 (3) | 14 % |
| Apple Watch | ? | 85 | 2 900 (65) | - | 4 500 (20) | 55 % |
| iPhone 13 mini | 128 | 66 | 6 799 (61) | - | 6 500 (5) | 5 % |
| iPhone 14 Pro | 256 | 61 | 10 000 (58) | - | 15 000 (3) | 50 % |
| iPhone 11 | 64 | 61 | 3 000 (51) | - | 2 700 (10) | 11 % |
| iPhone 14 Pro Max | 128 | 61 | 11 000 (58) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 56 | 3 999 (49) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 18 Pro Max | 256 | 55 | 34 500 (55) | - | - | - |
| iPhone 11 | 128 | 50 | 3 400 (38) | - | 3 625 (12) | 7 % |
| iPhone SE 2 | 64 | 49 | 2 200 (49) | - | - | - |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 446 | 23 900 |
| 2024 | 2 | 621 | 17 000 |
| 2023 | 3 | 749 | 13 500 |
| 2022 | 4 | 565 | 9 500 |
| 2021 | 5 | 540 | 7 000 |
| 2020 | 6 | 395 | 4 500 |
| 2019 | 7 | 204 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 27 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 151 | +8 % |
| new | 93 | +12 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1721 | 100 |
| Jihomoravský | 679 | 100 |
| Moravskoslezský | 506 | 103 |
| Středočeský | 445 | 96 |
| Jihočeský | 229 | 103 |
| Ústecký | 216 | 96 |
| Plzeňský | 172 | 100 |
| Olomoucký | 159 | 107 |
| Královéhradecký | 151 | 100 |
| Zlínský | 129 | 100 |
| Pardubický | 126 | 100 |
| Liberecký | 120 | 95 |
| Vysočina | 111 | 97 |
| Karlovarský | 60 | 98 |
| Neznámý | 21 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 950 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 000 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 950 | 8 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 490 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 950 | 9 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 15 000 | 10 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 950 | 12 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 12 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 12 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 950 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 100 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 100 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 095 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 4 | 7.0 |
| iPhone SE 1 | 5 | 7.0 |
| iPhone 14 Plus | 31 | 10.9 |
| iPhone 16 Pro Max | 370 | 11.5 |
| iPhone 17 Air | 13 | 11.5 |
| iPhone 15 Plus | 30 | 12.2 |
| iPad Pro 13 | 3 | 13.0 |
| iPhone 18 Pro | 277 | 13.1 |
| iPhone 16 Pro | 454 | 13.3 |
| iPhone 16 Promax | 5 | 13.4 |
| iPhone 17 Pro | 292 | 13.4 |
| iPhone 17 | 217 | 13.5 |
| iPhone 17 Pro Max | 379 | 13.9 |
| Apple Watch Ultra 3 | 22 | 14.6 |
| iPhone 13 | 358 | 14.7 |
| iPhone 15 | 236 | 14.9 |
| iPhone 15 Pro Max | 215 | 15.0 |
| iPhone 16 Plus | 46 | 15.2 |
| iPhone XR | 64 | 15.5 |
| iPhone 16e | 50 | 15.6 |
| iPhone 16 | 162 | 16.1 |
| Apple Watch Series 10 | 28 | 16.2 |
| iPhone 18 Pro Max | 162 | 16.4 |
| iPhone 15 Pro | 342 | 16.4 |
| iPhone 17e | 26 | 16.9 |
| iPad Mini | 14 | 17.2 |
| iPhone 12 Pro | 79 | 17.2 |
| iPhone 13 mini | 128 | 17.2 |
| iPhone 14 | 197 | 17.4 |
| iPhone 14 Pro Max | 126 | 17.5 |
| iPad (10. gen) | 6 | 17.7 |
| iPhone 12 | 173 | 17.8 |
| iPhone SE 2 | 117 | 17.8 |
| iPhone SE | 21 | 18.2 |
| iPhone 12 Pro Max | 43 | 18.3 |
| iPhone 14 Pro | 263 | 18.9 |
| iPad (11. gen) | 16 | 19.0 |
| iPhone XS Max | 13 | 19.2 |
| iPad Air | 42 | 19.2 |
| iPad (8. gen) | 3 | 19.3 |
| iPhone 12 mini | 107 | 19.8 |
| iPad (9. gen) | 11 | 20.1 |
| iPad | 11 | 20.2 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPad Air (5. gen) | 3 | 20.3 |
| iPad Pro 11 | 12 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 13 Pro | 202 | 21.5 |
| iPhone 11 | 152 | 21.5 |
| iPhone 13 Pro Max | 74 | 21.6 |
| AirPods Max | 8 | 21.8 |
| iPhone SE 3 | 32 | 22.5 |
| iPhone 11 Pro | 39 | 22.7 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch SE | 35 | 24.3 |
| Apple Watch Series 9 | 6 | 25.0 |
| iPad (5. gen) | 3 | 25.0 |
| iPhone 11 Pro Max | 20 | 25.1 |
| AirPods Pro | 14 | 25.9 |
| iPhone 5 | 6 | 27.3 |
| iPhone 6 | 11 | 28.7 |
| iPhone X | 29 | 29.7 |
| iPhone 8 Plus | 8 | 29.8 |
| Apple Watch | 68 | 30.2 |
| iPhone XS | 29 | 30.6 |
| iPad (7. gen) | 7 | 31.3 |
| iPad Pro | 6 | 31.7 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| Apple Watch Series 11 | 12 | 33.9 |
| Apple Watch Ultra 2 | 13 | 34.7 |
| iPhone 8 | 43 | 34.9 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPhone 7 | 32 | 36.6 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 9 | 41.9 |
| AirPods 4 | 3 | 50.3 |
