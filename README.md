# Malaysia Devkit (`v1.0.2`)

A comprehensive, zero-dependency, developer-ready collection of **26 structured Malaysian reference datasets** (**2,473 total records**) distributed in **Formatted JSON**, **Minified JSON (jsDelivr CDN-ready)**, **CSV**, and a unified **SQLite (`malaysia.sqlite`)** database.

**Live Explorer:** https://dhiyafaris.github.io/malaysia-devkit/

---

## Included Datasets (26 Modules · 2,473 Records)

### Administration, Geography & Governance
| Module | Records | Description |
| :--- | :---: | :--- |
| `states` | 16 | All 13 states & 3 federal territories (`01`–`16`), capitals, ISO 3166-2:MY codes, MyKad codes & shipping zones |
| `districts_mukim` | 142 | Administrative districts (*Daerah / Jajahan*) and major *Mukims* mapped by `state_id` |
| `postcodes` | 118 | Core urban, administrative & commercial postcodes mapped to city, district & `state_id` |
| `pbt` | 155 | All 155 Local Authorities (*DBKL, MB, MP, MD, Perbadanan*) across Malaysia |
| `parliament` | 222 | All 222 *Dewan Rakyat* federal constituencies (`P.001` – `P.222`) |
| `dun` | 600 | All 600 State Legislative Assembly (*DUN*) seats (`N.01` – `N.82`) linked to `parliament_id` |
| `islands_mountains` | 38 | Major Malaysian islands and highest mountain peaks (including all Peninsular G7 peaks & elevation in meters) |

### Finance, Tax & Business Compliance
| Module | Records | Description |
| :--- | :---: | :--- |
| `banks` | 35 | Commercial, Islamic, all 5 licensed Digital Banks & DuitNow e-wallets with FPX B2C/B2B codes & BIC |
| `bursa_sectors_indices` | 20 | Official Bursa Malaysia market sectors and benchmark indices (`FBMKLCI`, `FBMSHA`, `FBMACE`, etc.) |
| `msic_codes` | 246 | Key 5-digit Malaysia Standard Industrial Classification (MSIC) codes for SSM & e-Invoice integration |
| `e_invoice_codes` | 68 | LHDN MyInvois reference tables (Document Types, Tax Types, Payment Modes & Classification `001`–`045`) |
| `epf_socso_eis_rates` | 10 | Statutory KWSP (EPF), PERKESO (SOCSO) & SIP (EIS) contribution rates and monthly salary ceilings |

### Infrastructure, Transit & Logistics
| Module | Records | Description |
| :--- | :---: | :--- |
| `transit_stations` | 91 | Klang Valley rail & rapid transit stations (MRT Kajang/Putrajaya, LRT Kelana Jaya, Monorail & ERL) |
| `highway_tolls` | 30 | Malaysian expressway codes (`E1`–`E38`), operators, toll systems (open vs closed) & payment modes |
| `airport_seaport_codes` | 35 | Malaysian international/domestic airports (IATA/ICAO) and federal/state seaports (UN/LOCODE) |
| `courier_prefixes` | 12 | Tracking number prefixes, regex patterns & tracking URLs for major Malaysian couriers (Pos Laju, J&T, SPX, etc.) |

### Public Services, Calendar, Identity & Culture
| Module | Records | Description |
| :--- | :---: | :--- |
| `holidays` | 141 | Federal & state public holidays for **2026–2028**, including an `is_tentative` flag for provisional 2028 lunar/religious dates |
| `jakim_prayer_zones` | 59 | All 59 official JAKIM *e-Solat* prayer zone codes (`WLY01`, `SGR01`, `JHR02`, etc.) mapped to districts |
| `ipt` | 106 | 20 Public Universities (UA), 36 Polytechnics & 50 major Private Universities/Colleges |
| `public_hospitals` | 53 | Major Ministry of Health (KKM) state/specialist hospitals & national medical institutes with phone numbers |
| `courthouses` | 28 | Palace of Justice, High Courts, Sessions & Magistrates court complexes across Malaysia |
| `ic_birthplaces` | 86 | Official JPN MyKad 2-digit state (`01`–`59`) and foreign country (`60`–`99`) birth codes |
| `malaysian_honorifics` | 25 | Federal, state, political, judicial, religious, academic & professional titles with formal salutations |
| `plate_prefixes` | 46 | JPJ vehicle registration prefixes by state, region, electric vehicle (`EV`), diplomatic & special series |
| `telcos` | 14 | Malaysian MNOs & MVNOs mapped to `+60` mobile number prefixes |
| `manglish_slang_glossary` | 100 | 100 everyday Malaysian & Manglish terms across food/kopitiam, particles, social, office, traffic & texting |

---

## Quick Usage via jsDelivr CDN

Fetch any minified JSON module directly in your frontend or Node.js project without installing packages:

```javascript
// Fetch LHDN MyInvois reference codes
const einvoice = await fetch(
  "https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/e_invoice_codes.min.json"
).then(res => res.json());

// Fetch all 59 JAKIM e-Solat prayer zones
const prayerZones = await fetch(
  "https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/jakim_prayer_zones.min.json"
).then(res => res.json());

// Auto-detect Malaysian courier from tracking number
const couriers = await fetch(
  "https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min/courier_prefixes.min.json"
).then(res => res.json());
```

---

## Data Integrity Note (`holidays.json`)

- **2026 & 2027:** Gazetted and confirmed dates (`"is_tentative": false`).
- **2028:** Fixed calendar holidays (New Year, Labour Day, Merdeka Day, Malaysia Day, Christmas, and fixed state ruler birthdays) are marked `"is_tentative": false`, while lunar and religious dates subject to official sighting/gazettement are explicitly flagged `"is_tentative": true`.

---

## Repository Structure

```text
malaysia-devkit/
├── index.html                   # 12-section interactive dataset explorer & CDN generator
├── README.md                    # Documentation & schema overview
├── LICENSE                      # Apache 2.0 (Code & UI)
├── LICENSE-DATA                 # CC BY 4.0 (Datasets)
├── scripts/
│   └── build.py                 # Compiles all 26 JSON sources -> MIN JSON, CSV & SQLite
└── data/
    ├── json/*.json              # 26 formatted JSON source datasets
    ├── json/min/*.min.json      # 26 minified JSON files for CDN consumption
    ├── csv/*.csv                # 26 flat CSV files
    └── sqlite/malaysia.sqlite   # Unified SQLite database (26 tables + _metadata + indexes)
```

---

## Rebuilding Locally

Requires Python 3.8+ (standard library only — no `pip install` required):

```bash
python scripts/build.py
```

---

## Contributing

Contributions from the Malaysian developer community are welcome! Whether you want to fix a postcode, expand MSIC codes, or add new datasets, please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a Pull Request or opening a [Data Submission Issue](../../issues/new/choose).

---

## Dual License

- **Datasets (`data/*`):** Licensed under **Creative Commons Attribution 4.0 International (`CC BY 4.0`)**.
- **Code & Explorer UI (`index.html`, `scripts/*`):** Licensed under **Apache License 2.0**.
