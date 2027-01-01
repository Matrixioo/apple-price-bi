# Apple BI - report as of 2027-01-01

Active valid listings: **5417**, days of data: **30** (2026-11-30 - 2027-01-01)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 19681 | 13855 | 1983 | 148 | 64 | 54 | 993 | 257 | 496 | 24 | 1368 | 439 | 70 % |
| Hyperinzerce.cz | 33 | 21 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 64 % |
| Inzerko.cz | 1665 | 710 | 105 | 4 | 1 | 7 | 26 | 8 | 720 | 57 | 5 | 22 | 43 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4736 | 88 % | 100 % | 50 % | 45 % |
| Hyperinzerce.cz | 13 | 69 % | 46 % | 31 % | 69 % |
| Inzerko.cz | 668 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 208 | 6 000 (195) | - | 4 800 (13) | 25 % |
| iPhone 15 Pro | 128 | 171 | 12 999 (167) | - | 13 450 (4) | 3 % |
| iPhone 15 Pro Max | 256 | 167 | 14 900 (154) | - | 15 500 (13) | 4 % |
| iPhone 16 Pro | 128 | 157 | 16 000 (155) | - | 15 000 (2) | 7 % |
| iPhone 16 Pro Max | 256 | 150 | 18 500 (139) | - | 20 700 (11) | 12 % |
| iPhone 15 | 128 | 149 | 11 000 (145) | - | 10 845 (4) | 1 % |
| iPhone 14 Pro | 128 | 147 | 9 999 (135) | - | 10 500 (12) | 5 % |
| iPhone 16 Pro | 256 | 138 | 17 995 (132) | - | 18 650 (6) | 4 % |
| iPhone 17 Pro Max | 256 | 131 | 25 990 (125) | - | 26 500 (6) | 2 % |
| iPhone 17 Pro | 256 | 128 | 23 900 (122) | - | 27 500 (6) | 15 % |
| iPhone 15 Pro | 256 | 116 | 14 490 (108) | - | 16 500 (8) | 14 % |
| iPhone 14 | 128 | 113 | 7 900 (104) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 17 | 256 | 108 | 19 500 (105) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 18 Pro | 256 | 95 | 30 995 (94) | - | 33 500 (1) | 8 % |
| iPhone 16 | 128 | 93 | 14 945 (90) | - | 17 000 (3) | 14 % |
| iPhone 13 Pro | 128 | 88 | 8 000 (83) | - | 9 500 (5) | 19 % |
| Apple Watch | ? | 84 | 2 900 (64) | - | 4 500 (20) | 55 % |
| iPhone 13 mini | 128 | 73 | 6 500 (68) | - | 6 500 (5) | 0 % |
| iPhone 11 | 64 | 66 | 3 000 (57) | - | 2 500 (9) | 20 % |
| iPhone 14 Pro | 256 | 64 | 10 000 (61) | - | 15 000 (3) | 50 % |
| iPhone 12 | 64 | 62 | 3 999 (55) | 4 500 (1) | 4 250 (6) | 13 % |
| iPhone 14 Pro Max | 128 | 59 | 11 000 (56) | - | 13 000 (3) | 18 % |
| iPhone 12 mini | 64 | 54 | 4 500 (53) | - | 5 500 (1) | 22 % |
| iPhone 18 Pro Max | 256 | 51 | 34 500 (51) | - | - | - |
| iPhone 11 | 128 | 51 | 3 200 (39) | - | 3 625 (12) | 13 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 2 | 435 | 23 900 |
| 2024 | 3 | 648 | 16 999 |
| 2023 | 4 | 754 | 13 500 |
| 2022 | 5 | 582 | 9 500 |
| 2021 | 6 | 586 | 6 999 |
| 2020 | 7 | 409 | 4 499 |
| 2019 | 8 | 214 | 3 500 |
| 2018 | 9 | 92 | 2 500 |
| 2017 | 10 | 27 | 3 500 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 146 | +9 % |
| new | 93 | +13 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1733 | 100 |
| Jihomoravský | 700 | 100 |
| Moravskoslezský | 539 | 103 |
| Středočeský | 447 | 95 |
| Jihočeský | 247 | 103 |
| Ústecký | 212 | 95 |
| Plzeňský | 176 | 100 |
| Olomoucký | 164 | 108 |
| Královéhradecký | 164 | 100 |
| Zlínský | 137 | 100 |
| Pardubický | 135 | 98 |
| Liberecký | 131 | 96 |
| Vysočina | 112 | 97 |
| Karlovarský | 69 | 97 |
| Neznámý | 23 | 91 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 499 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 700 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 999 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPad Air | 256 | Bazoš.cz | Jihomoravský | 1 400 | 16 990 | 8 % | [link](https://pc.bazos.cz/inzerat/228338820/ipad-air-4-256gb-cellular.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 499 | 8 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPad Pro | ? | Bazoš.cz | Pardubický | 999 | 11 500 | 9 % | [link](https://pc.bazos.cz/inzerat/228313817/apple-ipad-pro-smart-keyboard-97.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 000 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 700 | 9 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 499 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 500 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 000 | 11 % | [link](https://mobil.bazos.cz/inzerat/228191951/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 499 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 050 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| iPhone 13 Pro | ? | Bazoš.cz | Moravskoslezský | 800 | 6 000 | 13 % | [link](https://mobil.bazos.cz/inzerat/226521769/predni-kamera-iphone-13-pro-original-demont.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 11 000 | 14 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 11 000 | 14 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Jihomoravský | 2 200 | 15 499 | 14 % | [link](https://pc.bazos.cz/inzerat/228332908/prodam-apple-ipad-air-2-128-gb.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 5 500 | 15 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| iPhone 18 Promax | 3 | 5.3 |
| Apple Watch Ultra 4 | 7 | 6.4 |
| iPhone SE 1 | 8 | 11.8 |
| iPhone 16 Pro Max | 451 | 12.1 |
| iPhone 18 Pro | 328 | 12.8 |
| iPhone 15 Plus | 45 | 12.8 |
| iPhone 17 Pro | 343 | 13.5 |
| iPhone 16 Pro | 524 | 13.5 |
| iPhone 16 Plus | 57 | 13.6 |
| iPad Air (5. gen) | 5 | 13.6 |
| iPhone 17 Pro Max | 447 | 13.7 |
| iPhone 17 | 263 | 14.0 |
| iPhone 16e | 64 | 14.2 |
| iPhone 14 Plus | 36 | 14.4 |
| iPad (10. gen) | 9 | 14.4 |
| Apple Watch Ultra 3 | 26 | 15.1 |
| Apple Watch Series 10 | 32 | 15.4 |
| iPhone 13 | 435 | 15.5 |
| iPhone 15 | 264 | 15.6 |
| iPhone 18 Pro Max | 203 | 15.9 |
| iPhone 16 | 192 | 16.1 |
| iPhone XR | 82 | 16.5 |
| iPhone 15 Pro | 417 | 16.8 |
| iPhone 14 | 232 | 17.2 |
| iPhone 15 Pro Max | 278 | 17.5 |
| iPhone 13 mini | 161 | 17.6 |
| iPhone 14 Pro Max | 157 | 17.8 |
| iPhone 17 Air | 18 | 17.8 |
| iPhone 17e | 32 | 17.8 |
| iPhone SE 2 | 142 | 18.0 |
| iPad (9. gen) | 14 | 18.0 |
| iPad (11. gen) | 17 | 18.1 |
| iPhone XS Max | 16 | 18.1 |
| iPhone 12 | 215 | 18.1 |
| iPhone 12 Pro | 97 | 18.3 |
| iPhone 14 Pro | 312 | 18.6 |
| iPad Pro 11 | 14 | 19.9 |
| iPad | 14 | 20.4 |
| iPhone 12 Pro Max | 50 | 20.8 |
| iPhone 11 | 187 | 21.1 |
| iPad Pro 13 | 7 | 21.3 |
| iPhone 16 Promax | 6 | 21.3 |
| iPad Air | 49 | 21.5 |
| iPhone 13 Pro Max | 83 | 22.0 |
| iPhone 12 mini | 131 | 22.2 |
| iPhone 13 Pro | 243 | 22.3 |
| iPhone SE 3 | 45 | 23.1 |
| AirPods Max | 11 | 23.3 |
| iPad (6. gen) | 3 | 23.3 |
| Apple Watch SE | 43 | 24.0 |
| iPhone SE | 30 | 24.3 |
| iPhone 11 Pro | 49 | 24.4 |
| iPhone 7 Plus | 13 | 24.4 |
| iPad (5. gen) | 3 | 25.0 |
| Apple Watch Ultra 1 | 9 | 25.3 |
| iPad Mini | 18 | 26.0 |
| Apple Watch Series 7 | 7 | 26.1 |
| iPad (8. gen) | 4 | 26.2 |
| Apple Watch Series 9 | 11 | 26.3 |
| AirPods Pro | 18 | 26.4 |
| iPhone 11 Pro Max | 21 | 26.8 |
| iPad (7. gen) | 8 | 27.6 |
| iPhone 5 | 8 | 28.4 |
| iPhone 6 | 11 | 28.7 |
| Apple Watch | 77 | 30.0 |
| Apple Watch Ultra 2 | 17 | 31.1 |
| Apple Watch Series 11 | 15 | 31.8 |
| iPad Pro 12.9 | 8 | 31.9 |
| AirPods 3 | 4 | 32.5 |
| iPhone 8 | 52 | 32.5 |
| iPhone XS | 35 | 32.7 |
| iPhone X | 35 | 33.0 |
| Apple Watch Ultra | 10 | 34.1 |
| AirPods Pro 2 | 12 | 34.5 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPad Pro | 7 | 35.9 |
| iPhone 8 Plus | 13 | 37.2 |
| iPhone 7 | 36 | 37.3 |
| AirPods 4 | 3 | 50.3 |
