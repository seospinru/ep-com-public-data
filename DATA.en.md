# Reading the EP Equipment data

[Browse categories](README.en.md) · [Русский](DATA.md)

## Sources and scope

On 17 December 2026, the product sitemap on ep-com.ru listed 281 URLs. Of these, 253 had a Product record and 28 were categories or filtered listings. Classification follows the ten main [catalogue sections](https://ep-com.ru/catalog/), sitemap grouping, product titles and listing links. Each canonical page has its own record. Several records can describe different configurations of one model.

Russian titles follow the source headings. English titles and labels were translated for this reference. A heading can be more specific than its category. For example, the reach truck section also includes a narrow-aisle stacker.

## Fields and relationships

The [data directory](data) contains UTF-8 tables. CSV files have a header row and comma-separated columns. A pipe `|` separates array items within a CSV cell. Missing values are JSON `null` or empty CSV cells. Import SKUs, designations and battery entries as text.

| Field | Meaning |
|---|---|
| `id`, `source_url` | A product ID is `ep-` plus the first 12 hex characters of the SHA-256 hash of the complete canonical URL in UTF-8. A URL change produces a new ID. |
| `category` | Matches an `id` in [categories.json](data/categories.json). |
| `title_ru`, `title_en` | Source heading and English translation. Numbers in a heading remain visible even when a specification is disputed. |
| `designation`, `sku` | The heading designation and the SKU string from Product markup. Multiple pages can share a SKU. |
| `capacity_kg`, `load_center_mm`, `lift_mm` | Listed capacity, load centre and lift height. These fields do not establish residual capacity at that height. |
| `drive_*`, `engine_model`, `mast_*`, `attachment_*` | Drive type, engine model, mast and attachment as listed in the specification table. |
| `battery_type_*`, `battery_spec_*` | Battery type and the V/Ah entry. Multi-battery entries retain the source notation without arithmetic. |
| `document_ids` | IDs of PDFs linked from this page. [documents.json](data/documents.json) contains one record per PDF URL. |
| `review_fields`, `checked_on` | Review codes and check date. Join [review.json](data/review.json) using `card_id`. |

## Reading a review flag

Checks compare the page heading, SKU and selected fields in the brief and full specification tables. They cover internal consistency on the source site. No physical tests or exhaustive manufacturer checks were performed.

- When the heading, h3 field or secondary lift entry disagree, `lift_mm` is blank. This includes possible rounding differences. A single unambiguous value from the table is retained.
- Six pages have different designations in their heading and SKU. The original strings remain available. The designation and technical fields are withheld until clarified. Missing SKUs stay blank.
- Some fields do not apply to all equipment types. A blank attachment field cannot establish that the equipment lacks an attachment.

## Evidence and links

The [link ledger](data/links.csv) records 284 HTML pages with status 200 and matching canonical URLs. For 101 PDFs the checks covered status 206, content type and the PDF signature in the first bytes. Timestamps include the time zone. Document labels describe the links on the source pages. Several labels can point to one file. The full content of all 101 files was not reviewed.

Both pages of the [EP DIN data sheet](https://ep-com.ru/ep-din-battery-series/assets/ep-din-battery-series-ru.pdf) were checked against the [series page](https://ep-com.ru/ep-din-battery-series/). [compatibility.json](data/compatibility.json) includes the relevant page number and file SHA-256. No truck-level fit was inferred from voltage or model names.

In [suggestions.json](data/suggestions.json) each row is a directed link found in the source page's similar offers section at collection time. Both `source_id` and `target_id` reference product pages. Forty links lead to other categories and have `same_category` set to `false`. Suggestions and ordering can change.

## Local verification

Run these commands from the project root with Python 3.10 or later.

```sh
python3 tools/build.py --check
python3 lookup.py --en --exact CPD15TVE3
```

The first command validates IDs, relationships, withheld fields, the link ledger and the derived files offline. Run `python3 tools/build.py` to rebuild CSV exports, category pages and HTML from local JSON. It does not fetch new pages. For a fresh snapshot, recheck the sources and update the link ledger and documentation dates.
