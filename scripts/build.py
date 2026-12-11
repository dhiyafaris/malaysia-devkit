import csv
import json
import os
import sqlite3

JSON_DIR = "data/json"
MIN_DIR = "data/json/min"
CSV_DIR = "data/csv"
SQLITE_PATH = "data/sqlite/malaysia.sqlite"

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
]

INDEXES = {
    "postcodes": ["postcode", "state_id"],
    "parliament": ["code", "state_id"],
    "dun": ["code", "parliament_id", "state_id"],
    "pbt": ["code", "category", "state_id"],
    "ic_birthplaces": ["code", "type", "state_id"],
    "plate_prefixes": ["prefix", "state_id"],
    "holidays": ["date", "year", "type"],
    "ipt": ["code", "category", "state_id"],
    "telcos": ["id", "type"],
    "banks": ["id", "category", "fpx_b2c", "bic"],
}


def serialize_val(val):
    if val is None:
        return None
    if isinstance(val, (list, dict)):
        return json.dumps(val, ensure_ascii=False)
    if isinstance(val, bool):
        return int(val)
    return val


def build_all():
    os.makedirs(MIN_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(SQLITE_PATH), exist_ok=True)

    if os.path.exists(SQLITE_PATH):
        os.remove(SQLITE_PATH)

    conn = sqlite3.connect(SQLITE_PATH)
    cur = conn.cursor()

    total_records = 0

    for mod in MODULES:
        src_path = os.path.join(JSON_DIR, f"{mod}.json")
        if not os.path.exists(src_path):
            print(f"[SKIP] {src_path} not found")
            continue

        with open(src_path, "r", encoding="utf-8") as f:
            records = json.load(f)

        total_records += len(records)

        # 1. Minified JSON
        min_path = os.path.join(MIN_DIR, f"{mod}.min.json")
        with open(min_path, "w", encoding="utf-8") as f:
            json.dump(records, f, separators=(",", ":"), ensure_ascii=False)

        if not records:
            continue

        headers = list(records[0].keys())

        # 2. CSV
        csv_path = os.path.join(CSV_DIR, f"{mod}.csv")
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for row in records:
                clean_row = {}
                for k in headers:
                    v = row.get(k)
                    if isinstance(v, list):
                        clean_row[k] = "|".join(str(x) for x in v)
                    elif v is None:
                        clean_row[k] = ""
                    else:
                        clean_row[k] = v
                writer.writerow(clean_row)

        # 3. SQLite Table
        cols_sql = ", ".join([f'"{h}" TEXT' for h in headers])
        cur.execute(f'CREATE TABLE "{mod}" ({cols_sql});')

        placeholders = ", ".join(["?"] * len(headers))
        insert_sql = f'INSERT INTO "{mod}" VALUES ({placeholders});'
        rows_to_insert = [
            tuple(serialize_val(row.get(h)) for h in headers) for row in records
        ]
        cur.executemany(insert_sql, rows_to_insert)

        for idx_col in INDEXES.get(mod, []):
            if idx_col in headers:
                cur.execute(f'CREATE INDEX "idx_{mod}_{idx_col}" ON "{mod}" ("{idx_col}");')

        print(f"[OK] {mod}: {len(records)} records -> min.json, csv, sqlite")

    conn.commit()
    conn.close()
    print(f"\nBuild complete! Total {len(MODULES)} tables ({total_records} records) in {SQLITE_PATH}")


if __name__ == "__main__":
    build_all()