# Pipeline accuracy: test sample

Random sample labelled with the help of AI, `data/quality/test.csv`: **140 listings**, stratified by marketplace. Accuracy is shown with a 95 % confidence interval (Wilson). Labelling rules are in `docs/quality_labelling.md`.

## 1. Filter: is the listing a sale of a working Apple device?

| | Pipeline: keep | Pipeline: reject |
|---|---|---|
| **Really a sale** | 72 | 6 (lost) |
| **Really noise** | 3 (leaked in) | 59 |

| Metric | Value | Meaning |
|---|---|---|
| Accuracy | 93.6 % (88-97 %) | share of listings classified correctly |
| Precision | 96.0 % (89-99 %) | of the kept listings, how many are real sales |
| Recall | 92.3 % (84-96 %) | of the real sales, how many were kept |

| Marketplace | n | Accuracy |
|---|---|---|
| bazos | 70 | 92.9 % (84-97 %) |
| inzerko | 70 | 94.3 % (86-98 %) |

## 2. Attributes (real sales the pipeline kept)

Price and region come straight from the scraped page; the rest is parsed from the title and description. An empty value counts as correct only if the listing really does not state it.

| Field | n | Accuracy | bazos | inzerko |
|---|---|---|---|---|
| Family | 72 | 100.0 % (95-100 %) | 100.0 % (93-100 %) | 100.0 % (85-100 %) |
| Model | 72 | 91.7 % (83-96 %) | 94.0 % (84-98 %) | 86.4 % (67-95 %) |
| Storage | 72 | 100.0 % (95-100 %) | 100.0 % (93-100 %) | 100.0 % (85-100 %) |
| Condition | 72 | 84.7 % (75-91 %) | 78.0 % (65-87 %) | 100.0 % (85-100 %) |
| Battery % | 72 | 98.6 % (93-100 %) | 98.0 % (90-100 %) | 100.0 % (85-100 %) |
| Price | 78 | 100.0 % (95-100 %) | 100.0 % (93-100 %) | 100.0 % (87-100 %) |
| Region | 78 | 97.4 % (91-99 %) | 98.1 % (90-100 %) | 96.0 % (80-99 %) |

## 3. All errors (29)

| Field | Pipeline | Truth | Marketplace | Title |
|---|---|---|---|---|
| battery_pct | (none) | 100 | bazos | [iPhone 11 64](https://mobil.bazos.cz/inzerat/226316296/iphone-11-64.php) |
| condition | like_new | used | bazos | [iPhone 16 Pro Max 256GB natural titan](https://mobil.bazos.cz/inzerat/225998918/iphone-16-pro-max-256gb-natural-titan.php) |
| condition | used | like_new | bazos | [Rozbalený iPhone 17 256GB White, baterie 100% v záruce](https://mobil.bazos.cz/inzerat/226272984/rozbaleny-iphone-17-256gb-white-baterie-100-v-zaruce.php) |
| condition | like_new | used | bazos | [iPhone 16 128gb zelený, 98% baterie](https://mobil.bazos.cz/inzerat/227255024/iphone-16-128gb-zeleny-98-baterie.php) |
| condition | used | like_new | bazos | [iPhone 17 256 GB Black v Záruce](https://mobil.bazos.cz/inzerat/227699672/iphone-17-256-gb-black-v-zaruce.php) |
| condition | new | used | bazos | [iPhone 14 128gb černý, baterie 89%](https://mobil.bazos.cz/inzerat/225601186/iphone-14-128gb-cerny-baterie-89.php) |
| condition | like_new | used | bazos | [IPhone 7 128GB, zlatý](https://mobil.bazos.cz/inzerat/227083306/iphone-7-128gb-zlaty.php) |
| condition | used | like_new | bazos | [iPhone 13 Pro, 256GB Silver](https://mobil.bazos.cz/inzerat/226852588/iphone-13-pro-256gb-silver.php) |
| condition | used | like_new | bazos | [(esim) iPhone 15 Pro 256GB Blue Titanium](https://mobil.bazos.cz/inzerat/227686710/esim-iphone-15-pro-256gb-blue-titanium.php) |
| condition | like_new | used | bazos | [Prodám iphone s powerbankou](https://mobil.bazos.cz/inzerat/226254270/prodam-iphone-s-powerbankou.php) |
| condition | new | like_new | bazos | [iPhone 17 - 256GB - 100% BAT - 12M ZÁRUKA - NOVÉ - BLACK](https://mobil.bazos.cz/inzerat/226339739/iphone-17-256gb-100-bat-12m-zaruka-nove-black.php) |
| condition | new | like_new | bazos | [Iphone 15pro Max](https://mobil.bazos.cz/inzerat/226906405/iphone-15pro-max.php) |
| model | iPad | iPad (7. gen) | bazos | [Ipad gen.7 Apple pencil gen.1](https://mobil.bazos.cz/inzerat/226427626/ipad-gen7-apple-pencil-gen1.php) |
| model | AirPods Pro | AirPods Pro 3 | inzerko | [Airpods 3 pro](https://inzerko.cz/show/airpods-3-pro) |
| model | Apple Watch | Apple Watch SE | bazos | [Apple Watch SE3 44 mm](https://mobil.bazos.cz/inzerat/227450742/apple-watch-se3-44-mm.php) |
| model | iPad Air | iPad Air (4. gen) | inzerko | [Apple IPad Air 4 (2022)](https://inzerko.cz/show/apple-ipad-air-4-2022) |
| model | iPhone SE | iPhone SE 2 | bazos | [Apple iPhone SE (128 GB, 2020)](https://mobil.bazos.cz/inzerat/227553849/apple-iphone-se-128-gb-2020.php) |
| model | iPhone 13 Promax | iPhone 13 Pro Max | inzerko | [iPhone 13 ProMax](https://inzerko.cz/show/iphone-13-promax) |
| region | Neznámý | Jihomoravský | inzerko | [iPhone 7 plus](https://inzerko.cz/show/iphone-7-plus) |
| region | Jihomoravský | Zlínský | bazos | [iPhone 14 128GB stříbrný - vizuálně jako nový (baterie 100%)](https://mobil.bazos.cz/inzerat/227687978/iphone-14-128gb-stribrny-vizualne-jako-novy.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Iphone Duo 256GB night sky](https://mobil.bazos.cz/inzerat/227418746/iphone-duo-256gb-night-sky.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Apple MacBook](https://pc.bazos.cz/inzerat/227544939/apple-macbook.php) |
| valid | 0 (accessory) | 1 | inzerko | [Apple Watch SE Nike GPS 44mm pouzdro z vesmírně šedého hliníku s antra](https://inzerko.cz/show/apple-watch-se-nike-gps-44mm-space-gray-aluminum-case-with-anthraciteblack-nike-sport-band) |
| valid | 0 (not_apple_device) | 1 | bazos | [Apple 13miny](https://mobil.bazos.cz/inzerat/227683026/apple-13miny.php) |
| valid | 1 | 0 | inzerko | [Dva iPhone 14 Pro 128 GB a 256 GB](https://inzerko.cz/show/dva-iphone-14-pro-128gb-i-256gb) |
| valid | 0 (accessory) | 1 | inzerko | [AirPods Pro 2 (2. generace) s pouzdrem MagSafe](https://inzerko.cz/show/airpods-pro-2-2nd-generation-s-magsafe-keisom-1) |
| valid | 0 (price_out_of_range) | 1 | inzerko | [iPhone 18 Pro vínový 2TB e-SIM. Nový.](https://inzerko.cz/show/iphone-18-pro-burgundy-2tb-e-sim-novyi) |
| valid | 1 | 0 | bazos | [IPhone 17 Pro max 256gb + watch 2 ultra](https://mobil.bazos.cz/inzerat/227669376/iphone-17-pro-max-256gb-watch-2-ultra.php) |
| valid | 1 | 0 | bazos | [Apple Watch řemínky](https://mobil.bazos.cz/inzerat/225962025/apple-watch-reminky.php) |
