# Malaysia Devkit (v1.0.1)

**The complete, one-stop open reference dataset kit for Malaysian web builders.**

Zero-bloat, developer-ready datasets covering Malaysian states, MyKad birthplace codes, postcodes, all 222 Parliament seats, all 600 State Legislative Assembly (DUN) seats, 155 Local Authorities (PBT), commercial & digital banks, DuitNow e-wallets, JPJ vehicle plate prefixes, 2026–2027 public holidays, higher education institutions (IPT), and telco number prefixes — available in **JSON**, **Minified JSON**, **CSV**, and **SQLite**.

---

## Live Explorer & Documentation

Explore all 11 datasets interactively and copy CDN URLs directly:  
**[https://dhiyafaris.github.io/malaysia-devkit/](https://dhiyafaris.github.io/malaysia-devkit/)**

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

## Instant CDN Usage (via jsDelivr)

Fetch any minified dataset directly in frontend or backend applications without installing packages:

```javascript
const CDN_BASE = '[https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min](https://cdn.jsdelivr.net/gh/dhiyafaris/malaysia-devkit@main/data/json/min)';

const [states, banks, dun, holidays] = await Promise.all([
  fetch(`${CDN_BASE}/states.min.json`).then(r => r.json()),
  fetch(`${CDN_BASE}/banks.min.json`).then(r => r.json()),
  fetch(`${CDN_BASE}/dun.min.json`).then(r => r.json()),
  fetch(`${CDN_BASE}/holidays.min.json`).then(r => r.json())
]);
