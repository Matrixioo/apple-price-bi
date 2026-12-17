# Pipeline accuracy: dev sample

Random sample labelled with the help of AI, `data/quality/dev.csv`: **168 listings**, stratified by marketplace. Accuracy is shown with a 95 % confidence interval (Wilson). Labelling rules are in `docs/quality_labelling.md`.

## 1. Filter: is the listing a sale of a working Apple device?

| | Pipeline: keep | Pipeline: reject |
|---|---|---|
| **Really a sale** | 91 | 2 (lost) |
| **Really noise** | 0 (leaked in) | 75 |

| Metric | Value | Meaning |
|---|---|---|
| Accuracy | 98.8 % (96-100 %) | share of listings classified correctly |
| Precision | 100.0 % (96-100 %) | of the kept listings, how many are real sales |
| Recall | 97.8 % (92-99 %) | of the real sales, how many were kept |

| Marketplace | n | Accuracy |
|---|---|---|
| bazos | 70 | 98.6 % (92-100 %) |
| hyperinzerce | 28 | 96.4 % (82-99 %) |
| inzerko | 70 | 100.0 % (95-100 %) |

## 2. Attributes (real sales the pipeline kept)

Price and region come straight from the scraped page; the rest is parsed from the title and description. An empty value counts as correct only if the listing really does not state it.

| Field | n | Accuracy | bazos | hyperinzerce | inzerko |
|---|---|---|---|---|---|
| Family | 91 | 100.0 % (96-100 %) | 100.0 % (93-100 %) | 100.0 % (81-100 %) | 100.0 % (87-100 %) |
| Model | 91 | 100.0 % (96-100 %) | 100.0 % (93-100 %) | 100.0 % (81-100 %) | 100.0 % (87-100 %) |
| Storage | 91 | 97.8 % (92-99 %) | 98.0 % (89-100 %) | 93.8 % (72-99 %) | 100.0 % (87-100 %) |
| Condition | 91 | 89.0 % (81-94 %) | 83.7 % (71-91 %) | 93.8 % (72-99 %) | 96.2 % (81-99 %) |
| Battery % | 91 | 98.9 % (94-100 %) | 100.0 % (93-100 %) | 100.0 % (81-100 %) | 96.2 % (81-99 %) |
| Price | 93 | 100.0 % (96-100 %) | 100.0 % (93-100 %) | 100.0 % (82-100 %) | 100.0 % (87-100 %) |
| Region | 93 | 95.7 % (89-98 %) | 98.0 % (90-100 %) | 82.4 % (59-94 %) | 100.0 % (87-100 %) |

## 3. All errors (19)

| Field | Pipeline | Truth | Marketplace | Title |
|---|---|---|---|---|
| battery_pct | (none) | 92 | inzerko | [Baterie iPhonu 12 64 GB na 92 %](https://inzerko.cz/show/iphone-12-64gb-baterie-92) |
| condition | like_new | used | bazos | [iPhone 14 Pro, 128 GB, 100 % baterie + 12 měsíců záruka](https://mobil.bazos.cz/inzerat/227160597/iphone-14-pro-128-gb-100-baterie-12-mesicu-zaruka.php) |
| condition | used | like_new | bazos | [IPhone 12 mini 128GB rok záruka](https://mobil.bazos.cz/inzerat/227272624/iphone-12-mini-129gb-rok-zaruka.php) |
| condition | like_new | used | bazos | [Apple iPhone 12 Pro128GB Blue,100% funkční,bat84%,zár.12mes](https://mobil.bazos.cz/inzerat/227451447/apple-iphone-13-128gb-blue100-funkcnibat88zar12mes.php) |
| condition | used | like_new | bazos | [IPhone 14 128GB rok záruka](https://mobil.bazos.cz/inzerat/227577797/iphone-14-128gb-rok-zaruka.php) |
| condition | used | like_new | inzerko | [Perfektní tablet iPad 10.9, WiFi, 64 GB, modrý](https://inzerko.cz/show/idealnyi-planset-ipad-109-wifi-64gb-goluboi) |
| condition | like_new | used | bazos | [📱Apple iPhone 13 128 GB – Midnight / ZÁRUKA](https://mobil.bazos.cz/inzerat/226910872/apple-iphone-13-128-gb-midnight-zaruka.php) |
| condition | new | used | bazos | [iPhone 6 - 64 GB  -  Silver +  příslušenství ZDARMA](https://mobil.bazos.cz/inzerat/227480123/iphone-6-64-gb-silver-prislusenstvi-zdarma.php) |
| condition | like_new | used | bazos | [iPhone 13, 128 GB, 91% baterka + 12 měsíců záruka](https://mobil.bazos.cz/inzerat/226801061/iphone-13-128-gb-91-baterka-12-mesicu-zaruka.php) |
| condition | like_new | used | bazos | [Apple iPhone 14 Pro Max 128GB - Zlatý](https://mobil.bazos.cz/inzerat/227293027/apple-iphone-14-pro-max-128gb-zlaty.php) |
| condition | new | like_new | hyperinzerce | [IPhone 16,128gb](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/38346496085494114827-iphone-16-128gb-nabidka-plzensky-kraj) |
| region | Neznámý | Zlínský | hyperinzerce | [Iphone 13 (128gb)](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/55856624159359220245-iphone-13-128gb-nabidka-novy-hrozenkov) |
| region | Moravskoslezský | Olomoucký | bazos | [Apple iPhone 15Pro 128GB](https://mobil.bazos.cz/inzerat/224966488/iphone-15pro.php) |
| region | Neznámý | Plzeňský | hyperinzerce | [Iphone 14](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/29235371347494694618-iphone-14-nabidka-predslav) |
| region | Neznámý | Moravskoslezský | hyperinzerce | [Iphone 13 (128gb)](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/71419039564179264163-iphone-13-128gb-nabidka-osoblaha) |
| storage_gb | (none) | 256 | bazos | [Iphone 17 Pro Max 257gb](https://mobil.bazos.cz/inzerat/227442824/iphone-17-pro-max-257gb.php) |
| storage_gb | 128 | (not stated) | hyperinzerce | [iPad (A16)](https://pocitace.hyperinzerce.cz/notebooky/inzerat/43643664756391797136-ipad-a16-nabidka-jihomoravsky-kraj) |
| valid | 0 (model_unknown) | 1 | bazos | [Macbook neo](https://pc.bazos.cz/inzerat/227678805/macbook-neo.php) |
| valid | 0 (not_apple_device) | 1 | hyperinzerce | [Prodám mobilní telefon Apple](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/45654729014169150636-prodam-mobilni-telefon-apple-nabidka-jihomoravsky-kraj) |
