import glob
import json
import os
import subprocess
import sys

json_files = sorted(glob.glob("data/json/*.json"))
if not json_files:
    print("ERROR: No JSON files found in data/json/")
    sys.exit(1)

for path in json_files:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list) or len(data) == 0:
        print(f"ERROR: {path} must be a non-empty JSON list")
        sys.exit(1)
    print(f"OK: {os.path.basename(path)} ({len(data)} records)")

subprocess.run([sys.executable, "scripts/build.py"], check=True)
print("Validation and build succeeded!")