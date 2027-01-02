# Apple BI - report as of 2027-01-02

Active valid listings: **5460**, days of data: **31** (2026-11-30 - 2027-01-02)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 20073 | 14102 | 2016 | 153 | 67 | 56 | 1012 | 262 | 515 | 24 | 1413 | 453 | 70 % |
| Hyperinzerce.cz | 35 | 23 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 66 % |
| Inzerko.cz | 1667 | 711 | 105 | 4 | 1 | 7 | 27 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4776 | 88 % | 100 % | 50 % | 44 % |
| Hyperinzerce.cz | 15 | 73 % | 53 % | 27 % | 67 % |
| Inzerko.cz | 669 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 214 | 5 999 (201) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 171 | 12 999 (167) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 169 | 14 900 (156) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro | 128 | 160 | 16 000 (158) | - | 15 000 (2) | 7 % |
| iPhone 15 | 128 | 156 | 10 999 (152) | - | 10 845 (4) | 1 % |
| iPhone 14 Pro | 128 | 152 | 10 000 (140) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro Max | 256 | 148 | 18 500 (137) | - | 20 700 (11) | 12 % |
| iPhone 16 Pro | 256 | 137 | 17 990 (131) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 134 | 25 945 (128) | - | 26 500 (6) | 2 % |
| iPhone 17 Pro | 256 | 129 | 23 900 (123) | - | 27 500 (6) | 15 % |
| iPhone 15 Pro | 256 | 120 | 14 490 (112) | - | 16 500 (8) | 14 % |
| iPhone 14 | 128 | 117 | 7 900 (108) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 110 | 19 500 (107) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 96 | 30 990 (95) | - | 33 500 (1) | 8 % |
| iPhone 16 | 128 | 96 | 14 790 (93) | - | 17 000 (3) | 15 % |
| iPhone 13 Pro | 128 | 90 | 8 000 (85) | - | 9 500 (5) | 19 % |
| Apple Watch | ? | 81 | 2 900 (61) | - | 4 500 (20) | 55 % |
| iPhone 13 mini | 128 | 77 | 6 395 (72) | - | 6 500 (5) | 2 % |
| iPhone 11 | 64 | 67 | 3 000 (58) | - | 2 500 (9) | 20 % |
| iPhone 14 Pro | 256 | 64 | 10 000 (61) | - | 15 000 (3) | 50 % |
| iPhone 12 | 64 | 61 | 3 999 (54) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 14 Pro Max | 128 | 61 | 11 000 (58) | - | 13 000 (3) | 18 % |
| iPhone 12 mini | 64 | 55 | 4 350 (54) | - | 5 500 (1) | 26 % |
| iPhone 18 Pro Max | 256 | 52 | 34 245 (52) | - | - | - |
| iPhone 11 | 128 | 51 | 3 200 (39) | - | 3 625 (12) | 13 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 2 | 441 | 23 900 |
| 2024 | 3 | 648 | 16 990 |
| 2023 | 4 | 769 | 13 500 |
| 2022 | 5 | 594 | 9 700 |
| 2021 | 6 | 596 | 6 999 |
| 2020 | 7 | 407 | 4 500 |
| 2019 | 8 | 214 | 3 500 |
| 2018 | 9 | 92 | 2 500 |
| 2017 | 10 | 26 | 3 645 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 147 | +8 % |
| new | 93 | +13 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1734 | 100 |
| Jihomoravský | 704 | 100 |
| Moravskoslezský | 559 | 103 |
| Středočeský | 450 | 95 |
| Jihočeský | 248 | 103 |
| Ústecký | 214 | 95 |
| Plzeňský | 174 | 100 |
| Olomoucký | 169 | 108 |
| Královéhradecký | 160 | 100 |
| Pardubický | 137 | 97 |
| Zlínský | 136 | 99 |
| Liberecký | 130 | 95 |
| Vysočina | 110 | 97 |
| Karlovarský | 69 | 96 |
| Neznámý | 23 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 245 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 000 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 800 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Air | 256 | Bazoš.cz | Jihomoravský | 1 400 | 17 995 | 8 % | [link](https://pc.bazos.cz/inzerat/228338820/ipad-air-4-256gb-cellular.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 000 | 9 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPad Pro | ? | Bazoš.cz | Pardubický | 999 | 11 500 | 9 % | [link](https://pc.bazos.cz/inzerat/228313817/apple-ipad-pro-smart-keyboard-97.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 10 999 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 800 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 000 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 250 | 11 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 11 490 | 13 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 11 490 | 13 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 000 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| iPad Air | 128 | Bazoš.cz | Vysočina | 2 000 | 15 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226570475/ipad-air-2-2014-128gb.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 5 500 | 15 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 9 | 7.0 |
| iPad Air (5. gen) | 6 | 11.7 |
| iPhone SE 1 | 8 | 11.8 |
| iPhone 16 Pro Max | 469 | 12.2 |
| iPhone 15 Plus | 45 | 12.8 |
| iPhone 18 Pro | 333 | 12.9 |
| iPhone 17 Pro | 348 | 13.4 |
| iPhone 16 Pro | 532 | 13.7 |
| iPhone 17 Pro Max | 456 | 13.7 |
| iPhone 14 Plus | 38 | 13.8 |
| iPhone 17 | 268 | 13.9 |
| iPhone 16 Plus | 59 | 14.3 |
| iPad (10. gen) | 9 | 14.4 |
| iPhone 16e | 66 | 14.8 |
| Apple Watch Ultra 3 | 26 | 15.1 |
| iPhone 13 | 443 | 15.5 |
| iPhone 15 | 267 | 15.8 |
| iPhone 18 Pro Max | 209 | 15.9 |
| iPhone 16 | 197 | 16.2 |
| Apple Watch Series 10 | 34 | 16.4 |
| iPhone XR | 83 | 16.4 |
| iPhone 15 Pro | 427 | 16.6 |
| iPhone 14 | 235 | 17.2 |
| iPhone 17e | 34 | 17.3 |
| iPhone 13 mini | 163 | 17.5 |
| iPhone 14 Pro Max | 160 | 17.6 |
| iPhone 15 Pro Max | 284 | 17.7 |
| iPhone 12 | 221 | 17.8 |
| iPhone SE 2 | 144 | 17.8 |
| iPad (9. gen) | 14 | 18.0 |
| iPhone 12 Pro | 100 | 18.0 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone XS Max | 16 | 18.1 |
| iPhone 17 Air | 20 | 18.1 |
| iPhone 14 Pro | 318 | 18.5 |
| iPad Pro 11 | 14 | 19.9 |
| iPad | 14 | 20.4 |
| iPhone 12 Pro Max | 51 | 20.9 |
| iPad Air | 48 | 21.0 |
| iPhone 11 | 191 | 21.1 |
| iPad Pro 13 | 7 | 21.3 |
| iPhone 16 Promax | 6 | 21.3 |
| iPhone 13 Pro Max | 85 | 22.0 |
| iPhone 13 Pro | 246 | 22.2 |
| iPhone 12 mini | 133 | 22.3 |
| iPhone 7 Plus | 14 | 23.0 |
| iPhone SE 3 | 45 | 23.1 |
| AirPods Max | 11 | 23.3 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch SE | 43 | 24.0 |
| iPhone 11 Pro | 49 | 24.4 |
| iPhone SE | 32 | 24.8 |
| iPad (5. gen) | 3 | 25.0 |
| Apple Watch Ultra 1 | 9 | 25.3 |
| iPad (8. gen) | 4 | 26.2 |
| Apple Watch Series 9 | 11 | 26.3 |
| AirPods Pro | 18 | 26.4 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPad (7. gen) | 9 | 27.6 |
| iPad Mini | 19 | 27.8 |
| iPhone 5 | 8 | 28.4 |
| iPhone 6 | 11 | 28.7 |
| Apple Watch | 80 | 29.6 |
| Apple Watch Series 7 | 8 | 30.5 |
| Apple Watch Ultra 2 | 17 | 31.1 |
| Apple Watch Series 11 | 15 | 31.8 |
| iPhone X | 36 | 32.2 |
| AirPods 3 | 4 | 32.5 |
| iPhone 8 | 52 | 32.5 |
| iPhone XS | 36 | 33.5 |
| Apple Watch Ultra | 10 | 34.1 |
| AirPods Pro 2 | 12 | 34.5 |
| iPad Pro 12.9 | 9 | 34.6 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPad Pro | 7 | 35.9 |
| iPhone 7 | 36 | 37.3 |
| iPhone 8 Plus | 14 | 38.9 |
| Apple Watch Series 12 | 3 | 42.3 |
| AirPods 4 | 3 | 50.3 |
