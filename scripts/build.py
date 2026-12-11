import csv
import json
import os
import sqlite3

MODULES = [
    "states",
    "banks",
    "postcodes",
    "parliament",
    "dun",
    "pbt",
    "ic_birthplaces",
    "plate_prefixes",
    "holidays",
    "ipt",
    "telcos",
    "msic_codes",
    "e_invoice_codes",
    "transit_stations",
    "highway_tolls",
    "public_hospitals",
    "courthouses",
    "districts_mukim",
    "islands_mountains",
    "jakim_prayer_zones",
    "malaysian_honorifics",
    "courier_prefixes",
    "airport_seaport_codes",
    "epf_socso_eis_rates",
    "bursa_sectors_indices",
    "manglish_slang_glossary",
]

JSON_DIR = "data/json"
MIN_DIR = "data/json/min"
CSV_DIR = "data/csv"
SQLITE_DIR = "data/sqlite"
SQLITE_PATH = os.path.join(SQLITE_DIR, "malaysia.sqlite")

os.makedirs(MIN_DIR, exist_ok=True)
os.makedirs(CSV_DIR, exist_ok=True)
os.makedirs(SQLITE_DIR, exist_ok=True)

if os.path.exists(SQLITE_PATH):
    os.remove(SQLITE_PATH)

conn = sqlite3.connect(SQLITE_PATH)
cur = conn.cursor()

cur.execute("""
    CREATE TABLE _metadata (
        key TEXT PRIMARY KEY,
        value TEXT
    )
""")
cur.executemany(
    "INSERT INTO _metadata (key, value) VALUES (?, ?)",
    [
        ("project", "Malaysia Devkit"),
        ("version", "1.0.2"),
        ("total_modules", str(len(MODULES))),
        ("license_data", "CC BY 4.0"),
        ("license_code", "Apache 2.0"),
    ],
)

total_records = 0

for mod in MODULES:
    src_path = os.path.join(JSON_DIR, f"{mod}.json")
    if not os.path.exists(src_path):
        raise FileNotFoundError(f"Missing required dataset: {src_path}")

    with open(src_path, "r", encoding="utf-8") as f:
        rows = json.load(f)

    total_records += len(rows)

    # 1. Write Minified JSON
    min_path = os.path.join(MIN_DIR, f"{mod}.min.json")
    with open(min_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, separators=(",", ":"), ensure_ascii=False)

    if not rows:
        continue

    headers = list(rows[0].keys())

    # 2. Write CSV (serialize list/dict columns as JSON strings)
    csv_path = os.path.join(CSV_DIR, f"{mod}.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for row in rows:
            flat_row = {}
            for k, v in row.items():
                if isinstance(v, (list, dict)):
                    flat_row[k] = json.dumps(v, ensure_ascii=False)
                elif v is None:
                    flat_row[k] = ""
                else:
                    flat_row[k] = v
            writer.writerow(flat_row)

    # 3. Create & Populate SQLite Table
    col_defs = []
    for h in headers:
        sample_val = next((r[h] for r in rows if r.get(h) is not None), "")
        if isinstance(sample_val, bool):
            col_type = "INTEGER"
        elif isinstance(sample_val, int):
            col_type = "INTEGER"
        elif isinstance(sample_val, float):
            col_type = "REAL"
        else:
            col_type = "TEXT"
        col_defs.append(f'"{h}" {col_type}')

    cur.execute(f'CREATE TABLE "{mod}" ({", ".join(col_defs)})')

    placeholders = ", ".join(["?"] * len(headers))
    quoted_cols = ", ".join([f'"{h}"' for h in headers])
    insert_sql = f'INSERT INTO "{mod}" ({quoted_cols}) VALUES ({placeholders})'

    records_to_insert = []
    for row in rows:
        vals = []
        for h in headers:
            v = row.get(h)
            if isinstance(v, (list, dict)):
                vals.append(json.dumps(v, ensure_ascii=False))
            elif isinstance(v, bool):
                vals.append(1 if v else 0)
            else:
                vals.append(v)
        records_to_insert.append(tuple(vals))

    cur.executemany(insert_sql, records_to_insert)

    # Helpful indexes for common foreign keys / lookup fields
    for idx_col in ["state_id", "code", "zone_code", "term", "category", "year"]:
        if idx_col in headers:
            cur.execute(f'CREATE INDEX "idx_{mod}_{idx_col}" ON "{mod}" ("{idx_col}")')

    print(f"[OK] {mod:25s} -> {len(rows):4d} rows")

cur.execute("INSERT INTO _metadata (key, value) VALUES (?, ?)", ("total_records", str(total_records)))
conn.commit()
conn.close()

print(f"\nBuild v1.0.2 complete! {len(MODULES)} modules, {total_records} total records compiled to JSON/MIN/CSV/SQLite.")