# malaysia-devkit

Clean, developer-ready reference datasets for Malaysian web applications — packaged in **JSON**, **Minified JSON**, **CSV**, and **SQLite**.

Built specifically for application developers building forms, payment gateways, shipping calculators, and civic directories without having to clean bulky statistical files.

## Included Datasets (`data/`)

* **`states` (16 records):** All 13 States & 3 Federal Territories, ISO 3166-2 codes, MyKad birth codes (`01`–`59`), capitals, and courier shipping zones (`peninsular` / `east_malaysia`).
* **`banks` (35 records):** Malaysian commercial banks, Islamic banks, all 5 BNM-licensed digital banks (GXBank, AEON Bank, Boost Bank, KAF Digital Bank, Ryt Bank), and DuitNow e-wallets (TNG eWallet, Boost, BigPay, ShopeePay, GrabPay, Setel, Merchantrade, Wise) with FPX B2C/B2B codes, SWIFT/BIC codes, and UI brand colors.
* **`postcodes` (118+ records):** Core Malaysian urban and district postcodes mapped to city, district, and `state_id`.
* **`parliament` (222 records):** Complete list of all 222 Malaysian Parliamentary constituencies (`P.001` – `P.222`) mapped to their respective states.

## Zero-Setup Static Endpoints (CDN)

```text
[https://cdn.jsdelivr.net/gh/](https://cdn.jsdelivr.net/gh/)<dhiyafaris>/malaysia-devkit@main/data/json/min/states.min.json
[https://cdn.jsdelivr.net/gh/](https://cdn.jsdelivr.net/gh/)<dhiyafaris>/malaysia-devkit@main/data/json/min/banks.min.json
[https://cdn.jsdelivr.net/gh/](https://cdn.jsdelivr.net/gh/)<dhiyafaris>/malaysia-devkit@main/data/json/min/postcodes.min.json
[https://cdn.jsdelivr.net/gh/](https://cdn.jsdelivr.net/gh/)<dhiyafaris>/malaysia-devkit@main/data/json/min/parliament.min.json
