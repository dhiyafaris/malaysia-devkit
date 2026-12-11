# Malaysia Devkit (v1.0.1)

**The complete, one-stop open reference dataset kit for Malaysian web builders.**

Structured, developer-ready datasets covering Malaysian states, MyKad birthplace codes, postcodes, all 222 Parliament seats, all 600 State Legislative Assembly (DUN) seats, 155 Local Authorities (PBT), commercial & digital banks, DuitNow e-wallets, JPJ vehicle plate prefixes, 2026–2027 public holidays, higher education institutions (IPT), and telco number prefixes — available in **JSON**, **Minified JSON**, **CSV**, and **SQLite**.

---

## Live Interactive Explorer

Explore all 11 datasets interactively, filter records, and copy CDN URLs in one click:  
[https://dhiyafaris.github.io/malaysia-devkit/](https://dhiyafaris.github.io/malaysia-devkit/)

---

## Available Datasets (11 Modules · 1,492 Records)

| Dataset | Records | Description | Key Fields |
| :--- | :---: | :--- | :--- |
| `states` | 16 | 13 States & 3 Federal Territories | `id`, `name`, `capital`, `iso_code`, `mykad_codes`, `shipping_zone`, `region` |
| `banks` | 35 | Commercial, Islamic, 5 Digital Banks & DuitNow E-Wallets | `id`, `name`, `short_name`, `category`, `fpx_b2c`, `fpx_b2b`, `bic`, `brand_color` |
| `postcodes` | 118 | Core city & administrative postcodes across Malaysia | `postcode`, `city`, `district`, `state_id` |
| `parliament` | 222 | All Dewan Rakyat constituencies (`P.001` – `P.222`) | `code`, `name`, `state_id` |
| `dun` | 600 | All State Legislative Assembly seats across 13 states | `code`, `name`, `parliament_id`, `state_id` |
| `pbt` | 155 | Local Authorities (Majlis Bandaraya, Perbandaran & Daerah) | `code`, `name`, `category`, `state_id` |
| `ic_birthplaces` | 86 | Complete JPN MyKad birthplace codes (States `01–59` & Countries `60–99`) | `code`, `place`, `type`, `state_id`, `iso` |
| `plate_prefixes` | 46 | JPJ vehicle registration plate prefixes & special series | `prefix`, `region`, `state_id`, `category` |
| `holidays` | 94 | Malaysian Federal & State Public Holidays (2026 & 2027) | `date`, `year`, `name`, `name_ms`, `type`, `is_recurring_fixed`, `states` |
| `ipt` | 106 | 20 Public Universities (UA), 36 Polytechnics & major Private Universities | `code`, `name`, `category`, `city`, `state_id` |
| `telcos` | 14 | MNO & MVNO telecommunications providers & `+60` mobile prefixes | `id`, `name`, `brand`, `type`, `prefixes`, `brand_color` |

---

## Instant CDN Usage (Zero-Install Static API)

All datasets are served globally via **jsDelivr CDN** with CORS enabled. You can fetch any minified JSON file directly in your frontend or backend app without installing packages or hosting local copies.

### JavaScript / Browser / Node.js

```javascript
const CDN = '[https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min](https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min)';

const [states, banks, dun, holidays] = await Promise.all([
  fetch(`${CDN}/states.min.json`).then(res => res.json()),
  fetch(`${CDN}/banks.min.json`).then(res => res.json()),
  fetch(`${CDN}/dun.min.json`).then(res => res.json()),
  fetch(`${CDN}/holidays.min.json`).then(res => res.json())
]);
```

### Python

```python
import urllib.request
import json

url = "https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/ic_birthplaces.min.json"
with urllib.request.urlopen(url) as res:
    birthplaces = json.loads(res.read().decode("utf-8"))
```

### Direct Minified JSON Endpoints

Copy any endpoint below to use directly in `fetch()`, Axios, cURL, or mobile apps:

```text
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/states.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/banks.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/postcodes.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/parliament.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/dun.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/pbt.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/ic_birthplaces.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/plate_prefixes.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/holidays.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/ipt.min.json
https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/telcos.min.json
```

---

## SQLite Database (`malaysia.sqlite`)

All 11 tables come pre-indexed and ready to embed in desktop, mobile, or server-side applications via `data/sqlite/malaysia.sqlite`:

```sql
-- Find all DUN seats under a specific Parliament constituency
SELECT d.code, d.name, s.name AS state
FROM dun d
JOIN states s ON d.state_id = s.id
WHERE d.parliament_id = 'P.102';

-- Find all Public Holidays applicable in Selangor ('10') in 2026
SELECT date, name, name_ms, type
FROM holidays
WHERE year = '2026' AND states LIKE '%"10"%';
```

---

## Repository Structure

```text
malaysia-devkit/
├── data/
│   ├── json/               # Formatted human-readable JSON files (11 modules)
│   ├── json/min/           # Minified production JSON files (11 modules)
│   ├── csv/                # Flat CSV exports for spreadsheets & SQL imports
│   └── sqlite/
│       └── malaysia.sqlite # Pre-indexed SQLite database (11 tables · 1,492 rows)
├── scripts/
│   └── build.py            # Zero-dependency Python builder (JSON -> Minified, CSV, SQLite)
├── index.html              # Interactive web explorer & documentation UI
├── LICENSE                 # Apache License 2.0 (Code & UI)
├── LICENSE-DATA            # Creative Commons Attribution 4.0 (Datasets)
└── README.md
```

---

## Rebuilding Data from Source

Edit any formatted source file inside `data/json/*.json` and run the zero-dependency Python build script to regenerate all minified JSON files, CSV files, and `data/sqlite/malaysia.sqlite`:

```bash
python scripts/build.py
```

---

## Dual Licensing

- **Datasets (`data/`):** Licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](LICENSE-DATA).
- **Code & Documentation (`scripts/`, `index.html`):** Licensed under the [Apache License 2.0](LICENSE).

Curated by **dhiyafaris**.
