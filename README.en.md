# EP Equipment in Russia. The ep-com.ru equipment catalogue

[Русский](README.md) · **English** · [Specifications](data/products.csv) · [Documents](data/documents.csv) · [Contacts](https://ep-com.ru/contacts/)

This snapshot covers **253 product pages in 10 categories** from the [Russian EP Equipment catalogue](https://ep-com.ru/catalog/) on 17 December 2026. Each record links to a specific configuration and includes Russian and English titles and selected specifications.

Use **Download raw file** on [index.html](index.html), open the file in a browser and select **English**. Search, filters, language switching and CSV export work offline. Source pages and PDFs require an internet connection.

## Browse by category

| Catalogue section | Pages | Source |
|---|---:|---|
| [Electric forklifts](catalog/electric-forklifts.en.md) | 79 | [Catalogue](https://ep-com.ru/catalog/electric-forklifts/) |
| [Internal combustion forklifts](catalog/ic-forklifts.en.md) | 71 | [Catalogue](https://ep-com.ru/catalog/diesel-forklift-trucks/) |
| [Electric stackers](catalog/stackers.en.md) | 42 | [Catalogue](https://ep-com.ru/catalog/electric-stackers/) |
| [Electric pallet trucks](catalog/pallet-trucks.en.md) | 32 | [Catalogue](https://ep-com.ru/catalog/pallet-transporters-electric/) |
| [Reach trucks](catalog/reach-trucks.en.md) | 19 | [Catalogue](https://ep-com.ru/catalog/reach-truck/) |
| [Tow tractors](catalog/tow-tractors.en.md) | 3 | [Catalogue](https://ep-com.ru/catalog/tractors/) |
| [Order pickers](catalog/order-pickers.en.md) | 3 | [Catalogue](https://ep-com.ru/catalog/order-pickers/) |
| [Container reach stackers](catalog/reach-stackers.en.md) | 2 | [Catalogue](https://ep-com.ru/catalog/richstakers/) |
| [Low-level order pickers](catalog/low-level-pickers.en.md) | 1 | [Catalogue](https://ep-com.ru/catalog/low-level-order-pickers/) |
| [Automated material handling](catalog/automation.en.md) | 1 | [Catalogue](https://ep-com.ru/catalog/avtomatizirovannaya-sistema-obrabotki-gruzov/) |

## Why a single SKU can appear twice

Two **EP CPD15TVE3** variants share a SKU, a rated capacity of 1,500 kg and a 500 mm load centre. The lift heights differ. Follow the link to the specific variant when comparing specifications.

| Configuration | Lift | Battery, V/Ah | Attachment |
|---|---:|---|---|
| [CPD15TVE3 4.35 m SS](https://ep-com.ru/catalog/elektricheskiy_pogruzchik_ep_cpd15tve3_gruzopodemnostyu_1500kg/) | 4,350 mm | 48/150 | Sideshift |
| [CPD15TVE3 4.5 m SS](https://ep-com.ru/catalog/elektricheskiy_pogruzchik_ep_cpd15tve3/) | 4,500 mm | 48/150 | Sideshift |

The [review log](data/review.csv) contains 31 observations across 28 pages. Sixteen pages show differing lift heights in the heading or specification table. Disputed values are blank in the corresponding data fields. Check the original page before using a specification for selection.

## Scope of documented compatibility

The [EP DIN 48 V page](https://ep-com.ru/ep-din-battery-series/) and page 2 of the [Russian data sheet](https://ep-com.ru/ep-din-battery-series/assets/ep-din-battery-series-ru.pdf) list **4PzS, 5PzS and 6PzS**. The [compatibility table](data/compatibility.csv) records the battery formats covered by this statement. Confirm fit for the individual truck and serial number separately.

[Site suggestions](data/suggestions.csv) record links from the similar offers section. Some lead to other categories. They provide no evidence that models, batteries or parts are interchangeable.

## Website and service

[NAK Machinery](https://ep-com.ru/services/) publishes the EP Equipment catalogue, documents and support information on [ep-com.ru](https://ep-com.ru/). Its [contact page](https://ep-com.ru/contacts/) lists offices in Moscow and Khimki, warehouses in Shchyolkovo and Obukhovo, and branches in Saint Petersburg and Kaliningrad.

[Service](https://ep-com.ru/services/servis/) · [Spare parts](https://ep-com.ru/services/zapchasti/) · [Attachments](https://ep-com.ru/attachments/) · [Warranty](https://ep-com.ru/guarantee/) · [PDF library](https://ep-com.ru/download/)

## Offline search from the command line

Run [lookup.py](lookup.py) with Python 3.10 or later. Search works across Russian and English text and ignores spaces, hyphens and case. Use `--exact` for a full designation, SKU or record ID.

```sh
python3 lookup.py --exact CPD15TVE3
python3 lookup.py --en EFL302 4800
python3 lookup.py --review --category reach-trucks
python3 lookup.py --json ES16-RS
```

## Data and verification

| Data | Formats |
|---|---|
| Product pages | [CSV](data/products.csv) · [JSON](data/products.json) |
| Categories | [CSV](data/categories.csv) · [JSON](data/categories.json) |
| Website, locations and services | [JSON](data/site.json) |
| Index of 101 PDFs | [CSV](data/documents.csv) · [JSON](data/documents.json) |
| Documented EP DIN formats | [CSV](data/compatibility.csv) · [JSON](data/compatibility.json) |
| 1,026 site suggestions | [CSV](data/suggestions.csv) · [JSON](data/suggestions.json) |
| Fields requiring review | [CSV](data/review.csv) · [JSON](data/review.json) |
| Checks for 385 URLs | [CSV](data/links.csv) |

[Data guide and verification](DATA.en.md) · [Руководство на русском](DATA.md)

Prices, stock and lead times change. Check with the distributor for current terms. This reference contains selected public facts. Full technical documents and images remain on the source website.
