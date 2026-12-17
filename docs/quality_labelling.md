# How to label the accuracy sample

`python quality.py sample` draws a random sample of listings (70 per marketplace, fewer if the
marketplace has fewer that day) into `data/quality/sample.csv`. Open it in Excel, read each
listing (title, description, or the page via `url`) and fill in the `true_*` columns with what
the listing *really* says. The pipeline's own answers are not in the file on purpose, so they
cannot influence the labels.

Then run `python quality.py evaluate`, which writes `output/quality.md`.

| Column | What to write |
|---|---|
| true_valid | `1` if this is a sale of one working, genuine Apple device with a price and a recognisable model, otherwise `0` (accessory, broken / for parts, "buying", exchange, replica, other brand, no price, iPhone without a generation) |
| true_family | `iPhone`, `iPad`, `MacBook`, `iMac`, `Mac mini`, `Mac Studio`, `Apple Watch` or `AirPods` |
| true_model | the model in the pipeline's naming, e.g. `iPhone 15 Pro`, `iPhone SE 3`, `iPhone 16e`, `iPad Air (5. gen)`, `iPad Pro 11`, `MacBook Air 13" M2`, `MacBook Pro 15" Intel`, `Apple Watch Series 9`, `AirPods Pro 2` |
| true_storage_gb | storage in GB (`128`, `1024` for 1 TB). Leave empty if the listing does not say it |
| true_condition | `new` (sealed / unused), `like_new` (jako nový, top stav, bez škrábanců) or `used` |
| true_battery_pct | battery health in %, empty if not stated |
| true_price_czk | the price as a number, empty if there is no price ("Dohodou") |
| true_region | kraj without the word "kraj": `Praha`, `Středočeský`, `Jihomoravský`, `Vysočina`, ...; `Neznámý` if it cannot be told |
| notes | anything unclear |

The current samples (dev and test) were labelled with the help of AI.

Decisions used in the current samples:
- Truth is what the scraped title and description say (list pages show a shortened description).
- `like_new` only for explicit wording: jako nový, zánovní, perfektní / top stav, bez škrábanců, stav A+, no signs of use. "Pěkný", "výborný" or "super stav" is `used`.
- A cracked display or back glass counts as damaged (`true_valid = 0`); a cracked screen protector does not.
- A listing offering "sale or exchange" with a price counts as a sale.
- "Rozbalený" (unboxed, otherwise new) is `like_new`; `new` means sealed / never used.
- Two devices in one listing (two phones, phone + watch, iPad + iPhone) is `true_valid = 0`; a phone with cables, cases or a power bank is a sale.

Rows with an empty `true_valid` are skipped, so the sample can be labelled in parts.
For rows with `true_valid = 0` only `true_valid` (and optionally `notes`) is needed.
