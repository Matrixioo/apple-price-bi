# Apple BI - report as of 2026-12-24

Active valid listings: **5212**, days of data: **22** (2026-11-30 - 2026-12-24)

## 1. Marketplaces and data quality

All listings ever seen, by validation result.

| Marketplace | Total | OK | accessory | buy_request | exchange | fake_or_partial | model_unknown | no_price | not_apple_device | other_brand | parts_or_broken | price_out_of_range | % valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bazoš.cz | 16751 | 11735 | 1786 | 122 | 53 | 41 | 910 | 208 | 412 | 20 | 1086 | 378 | 70 % |
| Hyperinzerce.cz | 31 | 19 | 1 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 1 | 61 % |
| Inzerko.cz | 1658 | 704 | 105 | 4 | 1 | 7 | 25 | 8 | 720 | 57 | 5 | 22 | 42 % |

### Field coverage (active valid listings)

Share of listings where the field was found. A low value means the listing does not say it or the parser missed it; how often the found values are *correct* is measured on a labelled sample in `output/quality.md`.

| Marketplace | n | Storage stated | Region known | Battery stated | Condition other than used |
|---|---|---|---|---|---|
| Bazoš.cz | 4529 | 88 % | 100 % | 49 % | 44 % |
| Hyperinzerce.cz | 14 | 71 % | 43 % | 36 % | 86 % |
| Inzerko.cz | 669 | 50 % | 99 % | 1 % | 2 % |

## 2. Median price (CZK): model x marketplace

Top 25 most frequent configurations, listing counts in brackets. Spread = difference between the cheapest and the most expensive marketplace.

| Model | GB | n | Bazoš.cz | Hyperinzerce.cz | Inzerko.cz | Spread |
|---|---|---|---|---|---|---|
| iPhone 13 | 128 | 184 | 6 000 (169) | 3 400 (2) | 4 800 (13) | 76 % |
| iPhone 15 Pro Max | 256 | 167 | 14 900 (154) | - | 15 500 (13) | 4 % |
| iPhone 15 Pro | 128 | 158 | 13 400 (155) | - | 13 900 (3) | 4 % |
| iPhone 14 Pro | 128 | 142 | 10 490 (130) | - | 10 500 (12) | 0 % |
| iPhone 16 Pro Max | 256 | 142 | 18 500 (131) | - | 20 700 (11) | 12 % |
| iPhone 17 Pro Max | 256 | 142 | 25 699 (136) | - | 26 500 (6) | 3 % |
| iPhone 15 | 128 | 137 | 11 400 (133) | - | 10 845 (4) | 5 % |
| iPhone 16 Pro | 128 | 131 | 16 000 (129) | - | 15 000 (2) | 7 % |
| iPhone 16 Pro | 256 | 130 | 18 000 (125) | - | 19 299 (5) | 7 % |
| iPhone 17 Pro | 256 | 121 | 23 990 (115) | - | 27 500 (6) | 15 % |
| iPhone 17 | 256 | 114 | 19 500 (111) | 8 200 (1) | 25 750 (2) | 214 % |
| iPhone 14 | 128 | 106 | 7 990 (97) | 4 000 (1) | 9 000 (8) | 125 % |
| iPhone 18 Pro | 256 | 103 | 31 000 (102) | - | 33 500 (1) | 8 % |
| iPhone 15 Pro | 256 | 100 | 14 500 (92) | - | 16 500 (8) | 14 % |
| Apple Watch | ? | 88 | 2 950 (68) | - | 4 500 (20) | 53 % |
| iPhone 13 Pro | 128 | 86 | 8 500 (79) | 8 300 (1) | 9 500 (6) | 14 % |
| iPhone 16 | 128 | 85 | 14 990 (82) | - | 17 000 (3) | 13 % |
| iPhone 14 Pro | 256 | 66 | 10 000 (63) | - | 15 000 (3) | 50 % |
| iPhone 13 mini | 128 | 62 | 6 800 (57) | - | 6 500 (5) | 5 % |
| iPhone 11 | 64 | 62 | 3 000 (52) | - | 2 700 (10) | 11 % |
| iPhone 18 Pro Max | 256 | 59 | 34 500 (59) | - | - | - |
| iPhone 14 Pro Max | 128 | 58 | 11 000 (55) | - | 13 000 (3) | 18 % |
| iPhone 12 | 64 | 51 | 4 000 (44) | 4 500 (1) | 4 250 (6) | 12 % |
| iPhone 12 mini | 64 | 48 | 4 500 (47) | - | 5 500 (1) | 22 % |
| iPhone 11 | 128 | 47 | 3 400 (35) | - | 3 625 (12) | 7 % |

## 3. iPhone depreciation: median used price by model release year

| Release year | Age (years) | n | Median CZK |
|---|---|---|---|
| 2025 | 1 | 444 | 23 990 |
| 2024 | 2 | 592 | 17 000 |
| 2023 | 3 | 724 | 13 500 |
| 2022 | 4 | 548 | 9 775 |
| 2021 | 5 | 530 | 7 000 |
| 2020 | 6 | 380 | 4 500 |
| 2019 | 7 | 200 | 3 500 |
| 2018 | 8 | 93 | 2 500 |
| 2017 | 9 | 28 | 3 300 |

## 4. Condition premium (median across configurations, relative to "used")

| Condition | Configurations | Premium |
|---|---|---|
| like_new | 156 | +8 % |
| new | 93 | +11 % |

## 5. Regional price index (100 = national median for the same configuration)

| Region | n | Index |
|---|---|---|
| Praha | 1701 | 100 |
| Jihomoravský | 671 | 100 |
| Moravskoslezský | 495 | 104 |
| Středočeský | 431 | 97 |
| Jihočeský | 227 | 103 |
| Ústecký | 201 | 96 |
| Plzeňský | 170 | 100 |
| Olomoucký | 155 | 107 |
| Královéhradecký | 148 | 100 |
| Pardubický | 125 | 100 |
| Zlínský | 125 | 100 |
| Liberecký | 114 | 96 |
| Vysočina | 110 | 97 |
| Karlovarský | 57 | 100 |
| Neznámý | 21 | 87 |

## 6. Deals (price <= 80 % of the configuration median)

A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.

| Model | GB | Marketplace | Region | Price | Median | % of median | Link |
|---|---|---|---|---|---|---|---|
| iPhone 18 Pro Max | 256 | Bazoš.cz | Středočeský | 990 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226298655/iphone-18-pro-max.php) |
| iPhone 18 Pro Max | 256 | Bazoš.cz | Praha | 1 000 | 34 500 | 3 % | [link](https://mobil.bazos.cz/inzerat/226330533/iphone-18-pro-max.php) |
| iPad Air | 128 | Bazoš.cz | Pardubický | 899 | 15 250 | 6 % | [link](https://pc.bazos.cz/inzerat/228106324/ipad-air-16gb-10.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 800 | 12 600 | 6 % | [link](https://mobil.bazos.cz/inzerat/227395397/iphone-14-pro-max-orig-front-camera-flex-predni-kamera.php) |
| iPad Pro | ? | Bazoš.cz | Zlínský | 800 | 11 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863702/original-apple-smart-folio-ipad-pro-air-11.php) |
| iPhone 17 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 800 | 25 500 | 7 % | [link](https://mobil.bazos.cz/inzerat/226049763/telesin-master-grip-for-apple-iphone-17-pro-max.php) |
| iPad Pro 11 | ? | Bazoš.cz | Zlínský | 800 | 10 994 | 7 % | [link](https://mobil.bazos.cz/inzerat/227863383/original-apple-folio-ipad-pro-air.php) |
| iPad Mini | 128 | Bazoš.cz | Liberecký | 1 000 | 13 000 | 8 % | [link](https://pc.bazos.cz/inzerat/228100797/ipad-mini-4.php) |
| iPad Air | 128 | Bazoš.cz | Ústecký | 1 300 | 15 250 | 9 % | [link](https://pc.bazos.cz/inzerat/228112795/ipad-air-2-128-gb.php) |
| iPhone 15 | 128 | Inzerko.cz | Praha | 999 | 11 400 | 9 % | [link](https://inzerko.cz/show/iphone-15-128gb) |
| iPhone 15 Pro Max | ? | Bazoš.cz | Jihomoravský | 1 500 | 16 000 | 9 % | [link](https://mobil.bazos.cz/inzerat/225628435/poloprofesionalni-foto-klec-apple-iphone-15-pro-max.php) |
| iPhone 14 Pro Max | ? | Bazoš.cz | Moravskoslezský | 1 200 | 12 600 | 10 % | [link](https://mobil.bazos.cz/inzerat/227981632/zadni-kamera-iphone-14-pro-max-originalni.php) |
| iPad Air | 128 | Bazoš.cz | Středočeský | 1 500 | 15 250 | 10 % | [link](https://pc.bazos.cz/inzerat/227338541/apple-ipad-air-2-128-gb-wi-fi-4g-lte.php) |
| iPad Air | 128 | Bazoš.cz | Jihočeský | 1 500 | 15 250 | 10 % | [link](https://pc.bazos.cz/inzerat/227525256/ipad-air-2-wi-fi-128-gb.php) |
| iPhone 16 | ? | Bazoš.cz | Jihomoravský | 1 500 | 14 745 | 10 % | [link](https://mobil.bazos.cz/inzerat/226124234/iphone-16-repair-kit.php) |
| iPad Mini | 128 | Bazoš.cz | Praha | 1 499 | 13 000 | 12 % | [link](https://mobil.bazos.cz/inzerat/226846733/prodam-ipad-mini-wifi-128-gb-retina-viz-realne-foto.php) |
| iPad Mini | 128 | Bazoš.cz | Moravskoslezský | 1 499 | 13 000 | 12 % | [link](https://pc.bazos.cz/inzerat/228088601/ipad-mini-4.php) |
| Apple Watch | ? | Bazoš.cz | Praha | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225971333/reminky-na-apple-watch-38mm-3-ks.php) |
| Apple Watch | ? | Bazoš.cz | Jihomoravský | 400 | 3 125 | 13 % | [link](https://mobil.bazos.cz/inzerat/225730676/originalni-apple-watch-magnetic-fast-charger-usbc-1-m-a25.php) |
| iPad Air | 128 | Bazoš.cz | Praha | 1 990 | 15 250 | 13 % | [link](https://pc.bazos.cz/inzerat/227687095/ipad-air-2-128-gb-wifi.php) |

## 7. Liquidity: days a listing stays online before it is removed

| Model | Ended listings | Avg days |
|---|---|---|
| Apple Watch Ultra 4 | 4 | 7.0 |
| iPhone SE 1 | 5 | 7.0 |
| iPhone 15 Plus | 29 | 10.5 |
| iPhone 14 Plus | 31 | 10.9 |
| iPhone 16 Pro Max | 353 | 11.2 |
| iPhone 17 Air | 13 | 11.5 |
| Apple Watch Ultra 3 | 21 | 12.4 |
| iPhone 17 | 206 | 12.8 |
| iPhone 18 Pro | 258 | 12.9 |
| iPhone 17 Pro | 272 | 13.2 |
| iPhone 16 Pro | 433 | 13.2 |
| iPhone 17 Pro Max | 360 | 13.6 |
| iPhone 13 | 337 | 14.4 |
| iPhone 15 Pro Max | 200 | 14.5 |
| iPhone 15 | 221 | 14.6 |
| iPhone XR | 61 | 15.1 |
| iPhone 16 Plus | 46 | 15.2 |
| iPhone 16 | 147 | 15.3 |
| iPhone 16e | 47 | 15.6 |
| Apple Watch Series 10 | 27 | 16.0 |
| iPhone 15 Pro | 335 | 16.0 |
| iPhone 12 Pro | 72 | 16.0 |
| iPhone 17e | 25 | 16.4 |
| iPhone 16 Promax | 4 | 16.5 |
| iPhone 12 | 163 | 16.5 |
| iPhone 18 Pro Max | 150 | 16.7 |
| iPhone 13 mini | 125 | 16.7 |
| iPhone SE | 19 | 17.1 |
| iPhone 14 Pro Max | 120 | 17.1 |
| iPhone 14 | 186 | 17.2 |
| iPad Mini | 14 | 17.2 |
| iPhone 12 Pro Max | 41 | 17.6 |
| iPad (10. gen) | 6 | 17.7 |
| iPhone 14 Pro | 241 | 17.7 |
| Apple Watch Series 9 | 5 | 17.8 |
| iPhone SE 2 | 111 | 17.9 |
| iPad | 10 | 18.6 |
| iPad (11. gen) | 16 | 19.0 |
| iPad Air | 40 | 19.3 |
| iPad (8. gen) | 3 | 19.3 |
| iPad (9. gen) | 10 | 19.7 |
| iPhone 12 mini | 101 | 19.7 |
| AirPods Pro | 12 | 20.0 |
| iPhone XS Max | 12 | 20.2 |
| Apple Watch Series 7 | 6 | 20.3 |
| iPhone 13 Pro Max | 72 | 21.2 |
| iPad Pro 11 | 12 | 21.3 |
| iPhone 7 Plus | 12 | 21.3 |
| iPhone 13 Pro | 189 | 21.4 |
| iPhone 11 | 145 | 21.5 |
| AirPods Max | 8 | 21.8 |
| iPhone SE 3 | 31 | 21.8 |
| iPhone 11 Pro | 38 | 22.2 |
| AirPods 3 | 3 | 23.0 |
| iPad (6. gen) | 3 | 23.3 |
| iPhone 11 Pro Max | 17 | 24.9 |
| Apple Watch SE | 33 | 25.4 |
| iPhone 8 Plus | 6 | 28.7 |
| Apple Watch | 62 | 29.3 |
| iPhone X | 27 | 29.3 |
| iPhone XS | 26 | 29.6 |
| iPhone 6 | 10 | 30.3 |
| iPad (7. gen) | 7 | 31.3 |
| Apple Watch Series 11 | 11 | 31.5 |
| Apple Watch Ultra 1 | 7 | 32.0 |
| iPad Pro 12.9 | 7 | 33.3 |
| iPhone 8 | 40 | 33.4 |
| iPhone 7 | 29 | 34.1 |
| Apple Watch Series 8 | 6 | 35.5 |
| iPad Pro | 5 | 37.2 |
| iPhone 5 | 4 | 37.2 |
| Apple Watch Ultra 2 | 12 | 37.5 |
| Apple Watch Ultra | 7 | 38.1 |
| AirPods Pro 2 | 8 | 44.6 |
| AirPods 4 | 3 | 50.3 |
