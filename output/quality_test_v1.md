# Pipeline accuracy: test sample

Random sample labelled with the help of AI `data/quality/test.csv`: **140 listings**, stratified by marketplace. Accuracy is shown with a 95 % confidence interval (Wilson). Labelling rules are in `docs/quality_labelling.md`.

## 1. Filter: is the listing a sale of a working Apple device?

| | Pipeline: keep | Pipeline: reject |
|---|---|---|
| **Really a sale** | 59 | 19 (lost) |
| **Really noise** | 4 (leaked in) | 58 |

| Metric | Value | Meaning |
|---|---|---|
| Accuracy | 83.6 % (77-89 %) | share of listings classified correctly |
| Precision | 93.7 % (85-98 %) | of the kept listings, how many are real sales |
| Recall | 75.6 % (65-84 %) | of the real sales, how many were kept |

| Marketplace | n | Accuracy |
|---|---|---|
| bazos | 70 | 75.7 % (65-84 %) |
| inzerko | 70 | 91.4 % (83-96 %) |

## 2. Attributes (real sales the pipeline kept)

Price and region come straight from the scraped page; the rest is parsed from the title and description. An empty value counts as correct only if the listing really does not state it.

| Field | n | Accuracy | bazos | inzerko |
|---|---|---|---|---|
| Family | 59 | 100.0 % (94-100 %) | 100.0 % (91-100 %) | 100.0 % (85-100 %) |
| Model | 59 | 88.1 % (77-94 %) | 89.5 % (76-96 %) | 85.7 % (65-95 %) |
| Storage | 59 | 98.3 % (91-100 %) | 97.4 % (87-100 %) | 100.0 % (85-100 %) |
| Condition | 59 | 86.4 % (75-93 %) | 78.9 % (64-89 %) | 100.0 % (85-100 %) |
| Battery % | 59 | 98.3 % (91-100 %) | 97.4 % (87-100 %) | 100.0 % (85-100 %) |
| Price | 78 | 100.0 % (95-100 %) | 100.0 % (93-100 %) | 100.0 % (87-100 %) |
| Region | 78 | 94.9 % (88-98 %) | 94.3 % (85-98 %) | 96.0 % (80-99 %) |

## 3. All errors (44)

| Field | Pipeline | Truth | Marketplace | Title |
|---|---|---|---|---|
| battery_pct | (none) | 100 | bazos | [iPhone 11 64](https://mobil.bazos.cz/inzerat/226316296/iphone-11-64.php) |
| condition | like_new | used | bazos | [iPhone 16 Pro Max 256GB natural titan](https://mobil.bazos.cz/inzerat/225998918/iphone-16-pro-max-256gb-natural-titan.php) |
| condition | used | like_new | bazos | [Rozbalený iPhone 17 256GB White, baterie 100% v záruce](https://mobil.bazos.cz/inzerat/226272984/rozbaleny-iphone-17-256gb-white-baterie-100-v-zaruce.php) |
| condition | new | used | bazos | [iPhone 14 128gb černý, baterie 89%](https://mobil.bazos.cz/inzerat/225601186/iphone-14-128gb-cerny-baterie-89.php) |
| condition | used | like_new | bazos | [Apple iPhone 17 Pro Max 256 GB](https://mobil.bazos.cz/inzerat/227594151/apple-iphone-17-pro-max-256-gb.php) |
| condition | used | like_new | bazos | [iPhone 13 Pro, 256GB Silver](https://mobil.bazos.cz/inzerat/226852588/iphone-13-pro-256gb-silver.php) |
| condition | new | like_new | bazos | [iPhone 17 - 256GB - 100% BAT - 12M ZÁRUKA - NOVÉ - BLACK](https://mobil.bazos.cz/inzerat/226339739/iphone-17-256gb-100-bat-12m-zaruka-nove-black.php) |
| condition | new | like_new | bazos | [iPhone 13 mini](https://mobil.bazos.cz/inzerat/227697413/iphone-13-mini.php) |
| condition | new | like_new | bazos | [Iphone 15pro Max](https://mobil.bazos.cz/inzerat/226906405/iphone-15pro-max.php) |
| model | MacBook | MacBook Air 15" M3 | bazos | [Apple MacBook](https://pc.bazos.cz/inzerat/227544939/apple-macbook.php) |
| model | iPad | iPad (7. gen) | bazos | [Ipad gen.7 Apple pencil gen.1](https://mobil.bazos.cz/inzerat/226427626/ipad-gen7-apple-pencil-gen1.php) |
| model | AirPods Pro | AirPods Pro 3 | inzerko | [Airpods 3 pro](https://inzerko.cz/show/airpods-3-pro) |
| model | Apple Watch | Apple Watch SE | bazos | [Apple Watch SE3 44 mm](https://mobil.bazos.cz/inzerat/227450742/apple-watch-se3-44-mm.php) |
| model | iPad Air | iPad Air (4. gen) | inzerko | [Apple IPad Air 4 (2022)](https://inzerko.cz/show/apple-ipad-air-4-2022) |
| model | iPhone SE | iPhone SE 2 | bazos | [Apple iPhone SE (128 GB, 2020)](https://mobil.bazos.cz/inzerat/227553849/apple-iphone-se-128-gb-2020.php) |
| model | iPhone 13 Promax | iPhone 13 Pro Max | inzerko | [iPhone 13 ProMax](https://inzerko.cz/show/iphone-13-promax) |
| region | Neznámý | Jihomoravský | inzerko | [iPhone 7 plus](https://inzerko.cz/show/iphone-7-plus) |
| region | Jihomoravský | Zlínský | bazos | [iPhone 14 128GB stříbrný - vizuálně jako nový (baterie 100%)](https://mobil.bazos.cz/inzerat/227687978/iphone-14-128gb-stribrny-vizualne-jako-novy.php) |
| region | Jihomoravský | Vysočina | bazos | [iPhone 15 Pro 128GB Černý, BATERIE 100%](https://mobil.bazos.cz/inzerat/226393973/iphone-15-pro-128gb-cerny-baterie-100.php) |
| region | Jihočeský | Vysočina | bazos | [Apple iPhone 11 Pro 64 GB, Midnight Green, super stav](https://mobil.bazos.cz/inzerat/226908851/apple-iphone-11-pro-64-gb-midnight-green-super-stav.php) |
| storage_gb | 16 | 512 | bazos | [Apple MacBook](https://pc.bazos.cz/inzerat/227544939/apple-macbook.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Iphone Duo 256GB night sky](https://mobil.bazos.cz/inzerat/227418746/iphone-duo-256gb-night-sky.php) |
| valid | 0 (fake_or_partial) | 1 | bazos | [IPhone 16 pro 128gb - perfektní stav + příslušenství](https://mobil.bazos.cz/inzerat/227651987/iphone-16-pro-128gb-perfektni-stav-prislusenstvi.php) |
| valid | 0 (parts_or_broken) | 1 | bazos | [iPhone 17 256 GB Black v Záruce](https://mobil.bazos.cz/inzerat/227699672/iphone-17-256-gb-black-v-zaruce.php) |
| valid | 0 (model_unknown) | 1 | inzerko | [iPhone 18Pro 256 GB](https://inzerko.cz/show/iphone-18pro-256gb) |
| valid | 0 (model_unknown) | 1 | bazos | [iPhone 18 Pro Max 256GB](https://mobil.bazos.cz/inzerat/226298641/iphone-18-pro-max-256gb.php) |
| valid | 0 (accessory) | 1 | inzerko | [Apple Watch SE Nike GPS 44mm pouzdro z vesmírně šedého hliníku s antra](https://inzerko.cz/show/apple-watch-se-nike-gps-44mm-space-gray-aluminum-case-with-anthraciteblack-nike-sport-band) |
| valid | 0 (not_apple_device) | 1 | bazos | [Apple 13miny](https://mobil.bazos.cz/inzerat/227683026/apple-13miny.php) |
| valid | 1 | 0 | inzerko | [Dva iPhone 14 Pro 128 GB a 256 GB](https://inzerko.cz/show/dva-iphone-14-pro-128gb-i-256gb) |
| valid | 0 (accessory) | 1 | inzerko | [AirPods Pro 2 (2. generace) s pouzdrem MagSafe](https://inzerko.cz/show/airpods-pro-2-2nd-generation-s-magsafe-keisom-1) |
| valid | 0 (model_unknown) | 1 | bazos | [iPhone 18 Pro 512 GB Glacier – eSIM, baterie 100 %](https://mobil.bazos.cz/inzerat/226966259/iphone-18-pro-512-gb-glacier-esim-baterie-100.php) |
| valid | 0 (model_unknown) | 1 | bazos | [IPhone 18 Pro Max Black 256gb](https://mobil.bazos.cz/inzerat/226299245/iphone-18-pro-max-black-256gb.php) |
| valid | 0 (model_unknown) | 1 | bazos | [IPhone 18 Pro Max](https://mobil.bazos.cz/inzerat/227710129/iphone-18-pro-max.php) |
| valid | 0 (model_unknown) | 1 | inzerko | [iPhone 18 Pro vínový 2TB e-SIM. Nový.](https://inzerko.cz/show/iphone-18-pro-burgundy-2tb-e-sim-novyi) |
| valid | 0 (parts_or_broken) | 1 | bazos | [Apple iPhone 16 128GB bílá, Top stav, 100% baterie](https://mobil.bazos.cz/inzerat/227494788/apple-iphone-16-128gb-bila-top-stav-100-baterie.php) |
| valid | 0 (accessory) | 1 | bazos | [Apple iPhone 17 256 GB – Mist Blue + 2 kryty](https://mobil.bazos.cz/inzerat/227504827/apple-iphone-17-256-gb-mist-blue-2-kryty.php) |
| valid | 0 (parts_or_broken) | 1 | bazos | [iPhone 14 Pro Max, baterie 100%](https://mobil.bazos.cz/inzerat/227583428/iphone-14-pro-max-baterie-100.php) |
| valid | 1 | 0 | inzerko | [AirPody](https://inzerko.cz/show/airpody) |
| valid | 1 | 0 | bazos | [IPhone 17 Pro max 256gb + watch 2 ultra](https://mobil.bazos.cz/inzerat/227669376/iphone-17-pro-max-256gb-watch-2-ultra.php) |
| valid | 0 (parts_or_broken) | 1 | bazos | [(esim) iPhone 15 Pro 256GB Blue Titanium](https://mobil.bazos.cz/inzerat/227686710/esim-iphone-15-pro-256gb-blue-titanium.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Prodám iphone s powerbankou](https://mobil.bazos.cz/inzerat/226254270/prodam-iphone-s-powerbankou.php) |
| valid | 0 (parts_or_broken) | 1 | bazos | [ Apple iPhone 17 Pro MAX 256GB Kosmicky oranžový - ZÁRUKA](https://mobil.bazos.cz/inzerat/227607812/apple-iphone-17-pro-max-256gb-kosmicky-oranzovy-zaruka.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Apple iPhone 18 Pro Max 512GB Burgundy - nové, neaktivované](https://mobil.bazos.cz/inzerat/227646828/apple-iphone-18-pro-max-512gb-burgundy-nove-neaktivovane.php) |
| valid | 1 | 0 | bazos | [Apple Watch řemínky](https://mobil.bazos.cz/inzerat/225962025/apple-watch-reminky.php) |
