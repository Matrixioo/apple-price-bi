# Pipeline accuracy: summary

How often the pipeline misreads a listing, measured on random samples labelled with the help of AI
(`python quality.py evaluate --set dev|test`, labelling rules in `docs/quality_labelling.md`).

Two samples are kept apart:

- **dev** (168 listings, 13 Dec 2026): used to find errors and fix the rules.
- **test** (140 other listings): labelled after the fixes and never used to tune them, so it gives the honest number.

Rules v1 = before the fixes, v2 = after. 95 % confidence intervals in brackets.

| Metric | dev v1 | dev v2 | **test v1** | **test v2** |
|---|---|---|---|---|
| Filter accuracy | 91 % (86-95) | 99 % (96-100) | 84 % (77-89) | **94 % (88-97)** |
| Precision (kept listings that are real sales) | 95 % | 100 % | 94 % | **96 %** |
| Recall (real sales that were kept) | 88 % | 98 % | 76 % | **92 %** |
| Model | 95 % | 100 % | 88 % | **92 %** |
| Storage | 94 % | 98 % | 98 % | **100 %** |
| Condition | 79 % | 89 % | 86 % | **85 %** |
| Battery % | 98 % | 99 % | 98 % | **99 %** |
| Price | 100 % | 100 % | 100 % | **100 %** |
| Region | 91 % | 96 % | 95 % | **97 %** |

The gap between dev v2 and test v2 is the expected overfitting: rules tuned on one sample look
better on it than on new data.

What was fixed in v2: iPhone 18 was rejected as an unknown model; "nová baterie" (new battery)
made a phone "new"; "perfektním stavu" and similar wording was not recognised as like new;
"+ příslušenství / + kabel / + pouzdro" bundles were rejected as accessories; "neblokovaný"
(not locked) was read as locked; a cracked screen protector was read as a broken phone;
RAM was taken as disk size on MacBooks; "iPhone SE (2022)", glued words like "15Pro";
3-digit postal codes for districts that cross region borders.

Known remaining errors (test sample): condition is the weakest field (about 85 %), because
sellers describe condition in free text and "like new" vs "used" is partly a judgement call;
models written only in the description ("Apple MacBook" + specs below); new product names the
rules do not know yet (iPhone Duo); listings with two devices in one ad.

Details and every single error: `output/quality_dev.md`, `output/quality_test.md`,
before the fixes: `output/quality_dev_v1.md`, `output/quality_test_v1.md`.
