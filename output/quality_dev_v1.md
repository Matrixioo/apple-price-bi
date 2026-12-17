# Pipeline accuracy

Random sample labelled with the help of AI: **168 listings**, stratified by marketplace. Accuracy is shown with a 95 % confidence interval (Wilson). Labelling rules are in `docs/quality_labelling.md`.

## 1. Filter: is the listing a sale of a working Apple device?

| | Pipeline: keep | Pipeline: reject |
|---|---|---|
| **Really a sale** | 82 | 11 (lost) |
| **Really noise** | 4 (leaked in) | 71 |

| Metric | Value | Meaning |
|---|---|---|
| Accuracy | 91.1 % (86-95 %) | share of listings classified correctly |
| Precision | 95.3 % (89-98 %) | of the kept listings, how many are real sales |
| Recall | 88.2 % (80-93 %) | of the real sales, how many were kept |

| Marketplace | n | Accuracy |
|---|---|---|
| bazos | 70 | 90.0 % (81-95 %) |
| hyperinzerce | 28 | 82.1 % (64-92 %) |
| inzerko | 70 | 95.7 % (88-99 %) |

## 2. Attributes (real sales the pipeline kept)

Price and region come straight from the scraped page; the rest is parsed from the title and description. An empty value counts as correct only if the listing really does not state it.

| Field | n | Accuracy | bazos | hyperinzerce | inzerko |
|---|---|---|---|---|---|
| Family | 82 | 100.0 % (96-100 %) | 100.0 % (92-100 %) | 100.0 % (76-100 %) | 100.0 % (87-100 %) |
| Model | 82 | 95.1 % (88-98 %) | 93.3 % (82-98 %) | 91.7 % (65-99 %) | 100.0 % (87-100 %) |
| Storage | 82 | 93.9 % (87-97 %) | 95.6 % (85-99 %) | 91.7 % (65-99 %) | 92.0 % (75-98 %) |
| Condition | 82 | 79.3 % (69-87 %) | 73.3 % (59-84 %) | 66.7 % (39-86 %) | 96.0 % (80-99 %) |
| Battery % | 82 | 97.6 % (92-99 %) | 100.0 % (92-100 %) | 91.7 % (65-99 %) | 96.0 % (80-99 %) |
| Price | 93 | 100.0 % (96-100 %) | 100.0 % (93-100 %) | 100.0 % (82-100 %) | 100.0 % (87-100 %) |
| Region | 93 | 91.4 % (84-96 %) | 90.0 % (79-96 %) | 82.4 % (59-94 %) | 100.0 % (87-100 %) |

## 3. All errors (51)

| Field | Pipeline | Truth | Marketplace | Title |
|---|---|---|---|---|
| battery_pct | (none) | 92 | inzerko | [Baterie iPhonu 12 64 GB na 92 %](https://inzerko.cz/show/iphone-12-64gb-baterie-92) |
| battery_pct | (none) | 100 | hyperinzerce | [Iphone 12](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/65634636350378831254-iphone-12-nabidka-mlada-boleslav) |
| condition | used | like_new | bazos | [iPhone 17 Pro Max, 256 GB, cosmic orange](https://mobil.bazos.cz/inzerat/227448378/iphone-17-pro-max-256-gb-cosmic-orange.php) |
| condition | used | like_new | bazos | [IPhone 12 mini 128GB rok záruka](https://mobil.bazos.cz/inzerat/227272624/iphone-12-mini-129gb-rok-zaruka.php) |
| condition | new | like_new | hyperinzerce | [MacBook Pro 16” nová baterie](https://pocitace.hyperinzerce.cz/notebooky/inzerat/80004065296813255272-macbook-pro-16-nova-baterie-nabidka-karlovarsky-kraj) |
| condition | new | used | bazos | [Prodám iPhone 8 64gb černý (100% kondice baterie)](https://mobil.bazos.cz/inzerat/227374133/prodam-iphone-8-64gb-cerny-100-kondice-baterie.php) |
| condition | used | like_new | bazos | [Mobil Apple iPhone 7 - 32 GB - bílý - krásný stav](https://mobil.bazos.cz/inzerat/227595723/mobil-apple-iphone-7-32-gb-bily-krasny-stav.php) |
| condition | new | used | bazos | [Apple iPhone 14 128 GB Červená](https://mobil.bazos.cz/inzerat/227635244/apple-iphone-14-128-gb-cervena.php) |
| condition | new | like_new | bazos | [Iphone 14 pro 128 gb zlatý](https://mobil.bazos.cz/inzerat/227715930/iphone-14-pro-128-gb-zlaty.php) |
| condition | used | like_new | bazos | [IPhone 14 128GB rok záruka](https://mobil.bazos.cz/inzerat/227577797/iphone-14-128gb-rok-zaruka.php) |
| condition | used | like_new | inzerko | [Perfektní tablet iPad 10.9, WiFi, 64 GB, modrý](https://inzerko.cz/show/idealnyi-planset-ipad-109-wifi-64gb-goluboi) |
| condition | like_new | used | bazos | [📱Apple iPhone 13 128 GB – Midnight / ZÁRUKA](https://mobil.bazos.cz/inzerat/226910872/apple-iphone-13-128-gb-midnight-zaruka.php) |
| condition | like_new | used | bazos | [iPhone 13, 128 GB, 91% baterka + 12 měsíců záruka](https://mobil.bazos.cz/inzerat/226801061/iphone-13-128-gb-91-baterka-12-mesicu-zaruka.php) |
| condition | new | used | bazos | [Apple iPhone 15Pro 128GB](https://mobil.bazos.cz/inzerat/224966488/iphone-15pro.php) |
| condition | new | used | bazos | [iPhone 13 Pro 128 GB – Alpine Green, nová baterie 100 %](https://mobil.bazos.cz/inzerat/226273128/iphone-13-pro-128-gb-alpine-green-nova-baterie-100.php) |
| condition | used | like_new | hyperinzerce | [Iphone 14](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/29235371347494694618-iphone-14-nabidka-predslav) |
| condition | like_new | used | bazos | [Apple iPhone 14 Pro Max 128GB - Zlatý](https://mobil.bazos.cz/inzerat/227293027/apple-iphone-14-pro-max-128gb-zlaty.php) |
| condition | used | like_new | hyperinzerce | [Iphone 13 (128gb)](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/71419039564179264163-iphone-13-128gb-nabidka-osoblaha) |
| condition | new | like_new | hyperinzerce | [IPhone 16,128gb](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/38346496085494114827-iphone-16-128gb-nabidka-plzensky-kraj) |
| model | MacBook | MacBook Neo | bazos | [Macbook neo](https://pc.bazos.cz/inzerat/227678805/macbook-neo.php) |
| model | iPhone 12 | iPhone 12 Pro | bazos | [Apple iPhone 12 Pro128GB Blue,100% funkční,bat84%,zár.12mes](https://mobil.bazos.cz/inzerat/227451447/apple-iphone-13-128gb-blue100-funkcnibat88zar12mes.php) |
| model | iPad | iPad (11. gen) | hyperinzerce | [iPad (A16)](https://pocitace.hyperinzerce.cz/notebooky/inzerat/43643664756391797136-ipad-a16-nabidka-jihomoravsky-kraj) |
| model | iPhone SE | iPhone SE 3 | bazos | [iPhone SE (2022) 64GB](https://mobil.bazos.cz/inzerat/226036642/iphone-se-2022-64gb.php) |
| region | Jihočeský | Vysočina | bazos | [iPhone 14 Pro, 128 GB, 100 % baterie + 12 měsíců záruka](https://mobil.bazos.cz/inzerat/227160597/iphone-14-pro-128-gb-100-baterie-12-mesicu-zaruka.php) |
| region | Neznámý | Zlínský | hyperinzerce | [Iphone 13 (128gb)](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/55856624159359220245-iphone-13-128gb-nabidka-novy-hrozenkov) |
| region | Jihočeský | Vysočina | bazos | [iPhone 13, 128 GB, 91% baterka + 12 měsíců záruka](https://mobil.bazos.cz/inzerat/226801061/iphone-13-128-gb-91-baterka-12-mesicu-zaruka.php) |
| region | Moravskoslezský | Olomoucký | bazos | [Apple iPhone 15Pro 128GB](https://mobil.bazos.cz/inzerat/224966488/iphone-15pro.php) |
| region | Neznámý | Plzeňský | hyperinzerce | [Iphone 14](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/29235371347494694618-iphone-14-nabidka-predslav) |
| region | Liberecký | Královéhradecký | bazos | [Apple iPhone 14 Pro Max 128GB - Zlatý](https://mobil.bazos.cz/inzerat/227293027/apple-iphone-14-pro-max-128gb-zlaty.php) |
| region | Neznámý | Moravskoslezský | hyperinzerce | [Iphone 13 (128gb)](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/71419039564179264163-iphone-13-128gb-nabidka-osoblaha) |
| region | Jihomoravský | Vysočina | bazos | [iPhone 13](https://mobil.bazos.cz/inzerat/225989769/iphone-13.php) |
| storage_gb | 16 | 512 | bazos | [PRODÁNO MacBook Pro m2 16gb / 512gb PRODÁNO](https://mobil.bazos.cz/inzerat/225776648/macbook-pro-m2-16gb-512gb.php) |
| storage_gb | 16 | 256 | inzerko | [MacBook Pro ****** / i7 / 16 GB / 256GB SSD / Radeon Pro 555X](https://inzerko.cz/show/macbook-pro-15-2019-i7-16gb-256gb-ssd-radeon-pro-555x) |
| storage_gb | 16 | 512 | inzerko | [MacBook Pro 15” 2018 / i7 / 16 GB RAM / 512 GB SSD](https://inzerko.cz/show/macbook-pro-15-2018-i7-16-gb-ram-512-gb-ssd) |
| storage_gb | (none) | 256 | bazos | [Iphone 17 Pro Max 257gb](https://mobil.bazos.cz/inzerat/227442824/iphone-17-pro-max-257gb.php) |
| storage_gb | 128 | (not stated) | hyperinzerce | [iPad (A16)](https://pocitace.hyperinzerce.cz/notebooky/inzerat/43643664756391797136-ipad-a16-nabidka-jihomoravsky-kraj) |
| valid | 0 (parts_or_broken) | 1 | bazos | [Iphone Xs 256Gb](https://mobil.bazos.cz/inzerat/227651828/iphone-xs-256gb.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Iphone 18 pro (256GB) Burgundy NOVY ZABALENY](https://mobil.bazos.cz/inzerat/225615355/iphone-18-pro-256gb-burgundy-novy-zabaleny.php) |
| valid | 0 (accessory) | 1 | hyperinzerce | [iPhone 12, 128GB + 2 USB kabely](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/42264948089564982436-iphone-12-128gb-2-usb-kabely-nabidka-praha-18) |
| valid | 0 (parts_or_broken) | 1 | hyperinzerce | [Apple iphone 17pro max](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/48321751759236549536-apple-iphone-17pro-max-nabidka-cela-cr) |
| valid | 0 (model_unknown) | 1 | bazos | [Apple iPhone 18Pro 256 Gb jako nový istyle](https://mobil.bazos.cz/inzerat/227703109/apple-iphone-18pro-256-gb-jako-novy-istyle.php) |
| valid | 1 | 0 | bazos | [Nový displej pro iPhone 16 Pro](https://mobil.bazos.cz/inzerat/225549491/novy-displej-pro-iphone-16-pro.php) |
| valid | 0 (model_unknown) | 1 | hyperinzerce | [Iphone](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/82053994039347929272-iphone-nabidka-pardubicky-kraj) |
| valid | 1 | 0 | bazos | [Original Apple Watch reminek 41mm Zeleny](https://mobil.bazos.cz/inzerat/225122589/original-apple-watch-reminek-41mm-zeleny.php) |
| valid | 0 (model_unknown) | 1 | bazos | [Iphone 18 pro max 512gb](https://mobil.bazos.cz/inzerat/227659328/iphone-18-pro-max-512gb.php) |
| valid | 0 (parts_or_broken) | 1 | hyperinzerce | [iPhone 13 Pro 256GB Sierra Blue – TOP STAV / SPĚCHÁ!](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/34731244052516306627-iphone-13-pro-256gb-sierra-blue-top-stav-specha-nabidka-cela-cr) |
| valid | 1 | 0 | inzerko | [MacBooku](https://inzerko.cz/show/macbook-2) |
| valid | 0 (not_apple_device) | 1 | hyperinzerce | [Prodám mobilní telefon Apple](https://mobily.hyperinzerce.cz/mobilni-telefony/inzerat/45654729014169150636-prodam-mobilni-telefon-apple-nabidka-jihomoravsky-kraj) |
| valid | 0 (fake_or_partial) | 1 | bazos | [iPhone 6 - 64 GB  -  Silver +  příslušenství ZDARMA](https://mobil.bazos.cz/inzerat/227480123/iphone-6-64-gb-silver-prislusenstvi-zdarma.php) |
| valid | 1 | 0 | inzerko | [Apple AirPods](https://inzerko.cz/show/apple-airpods) |
| valid | 0 (accessory) | 1 | inzerko | [Apple iPad 11 (2025) 128 GB + Apple Pencil + pouzdro](https://inzerko.cz/show/apple-ipad-11-2025-128-gb-apple-pencil-cexol) |
