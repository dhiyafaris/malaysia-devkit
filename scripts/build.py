import csv
import json
import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
JSON_DIR = ROOT_DIR / "data" / "json"
MIN_JSON_DIR = JSON_DIR / "min"
CSV_DIR = ROOT_DIR / "data" / "csv"
SQLITE_DIR = ROOT_DIR / "data" / "sqlite"
DB_PATH = SQLITE_DIR / "malaysia.sqlite"


def load_json(filename: str):
    with open(JSON_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def write_min_json(filename: str, data):
    MIN_JSON_DIR.mkdir(parents=True, exist_ok=True)
    out_name = filename.replace(".json", ".min.json")
    with open(MIN_JSON_DIR / out_name, "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"), ensure_ascii=False)


def write_csv(filename: str, rows: list[dict]):
    if not rows:
        return
    CSV_DIR.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with open(CSV_DIR / filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            clean_row = {}
            for k, v in row.items():
                if isinstance(v, list):
                    clean_row[k] = "|".join(str(x) for x in v)
                elif isinstance(v, bool):
                    clean_row[k] = 1 if v else 0
                elif v is None:
                    clean_row[k] = ""
                else:
                    clean_row[k] = v
            writer.writerow(clean_row)


def build_sqlite(states, banks, postcodes, parliament):
    SQLITE_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # 1. States Table
    cur.execute("""
        CREATE TABLE states (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            capital TEXT NOT NULL,
            iso_code TEXT NOT NULL,
            mykad_codes TEXT NOT NULL,
            shipping_zone TEXT NOT NULL,
            region TEXT NOT NULL
        )
    """)
    cur.executemany(
        "INSERT INTO states VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            (
                s["id"],
                s["name"],
                s["capital"],
                s["iso_code"],
                ",".join(s["mykad_codes"]),
                s["shipping_zone"],
                s["region"],
            )
            for s in states
        ],
    )

    # 2. Banks Table
    cur.execute("""
        CREATE TABLE banks (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            short_name TEXT NOT NULL,
            category TEXT NOT NULL,
            shariah_compliant INTEGER NOT NULL,
            fpx_b2c TEXT,
            fpx_b2b TEXT,
            bic TEXT NOT NULL,
            brand_color TEXT NOT NULL,
            active INTEGER NOT NULL
        )
    """)
    cur.executemany(
        "INSERT INTO banks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                b["id"],
                b["name"],
                b["short_name"],
                b["category"],
                1 if b["shariah_compliant"] else 0,
                b["fpx_b2c"],
                b["fpx_b2b"],
                b["bic"],
                b["brand_color"],
                1 if b["active"] else 0,
            )
            for b in banks
        ],
    )
    cur.execute("CREATE INDEX idx_banks_category ON banks(category)")
    cur.execute("CREATE INDEX idx_banks_bic ON banks(bic)")

    # 3. Postcodes Table
    cur.execute("""
        CREATE TABLE postcodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            postcode TEXT NOT NULL,
            city TEXT NOT NULL,
            district TEXT NOT NULL,
            state_id TEXT NOT NULL,
            state TEXT NOT NULL,
            FOREIGN KEY (state_id) REFERENCES states(id)
        )
    """)
    cur.executemany(
        "INSERT INTO postcodes (postcode, city, district, state_id, state) VALUES (?, ?, ?, ?, ?)",
        [
            (p["postcode"], p["city"], p["district"], p["state_id"], p["state"])
            for p in postcodes
        ],
    )
    cur.execute("CREATE INDEX idx_postcodes_code ON postcodes(postcode)")
    cur.execute("CREATE INDEX idx_postcodes_state ON postcodes(state_id)")

    # 4. Parliament Table
    cur.execute("""
        CREATE TABLE parliament (
            code TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            state_id TEXT NOT NULL,
            state TEXT NOT NULL,
            FOREIGN KEY (state_id) REFERENCES states(id)
        )
    """)
    cur.executemany(
        "INSERT INTO parliament VALUES (?, ?, ?, ?)",
        [(p["code"], p["name"], p["state_id"], p["state"]) for p in parliament],
    )
    cur.execute("CREATE INDEX idx_parliament_state ON parliament(state_id)")

    conn.commit()
    conn.close()


def main():
    states = load_json("states.json")
    banks = load_json("banks.json")
    postcodes = load_json("postcodes.json")
    parliament = load_json("parliament.json")

    datasets = {
        "states": states,
        "banks": banks,
        "postcodes": postcodes,
        "parliament": parliament,
    }

    for name, data in datasets.items():
        write_min_json(f"{name}.json", data)
        write_csv(f"{name}.csv", data)

    build_sqlite(states, banks, postcodes, parliament)
    print(
        f"Build selesai: {len(states)} states, {len(banks)} banks, "
        f"{len(postcodes)} postcodes, {len(parliament)} parliament."
    )


if __name__ == "__main__":
    main()