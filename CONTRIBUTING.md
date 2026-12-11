# Contributing to Malaysia Devkit

Thank you for helping keep Malaysia's open reference datasets accurate and up to date!

## Rules for Data Contributions

1. **Edit Source JSON Only:** Only add or modify files inside `data/json/`.
2. **Do Not Manually Edit Generated Files:** Never manually edit `data/json/min/*.min.json`, `data/csv/*.csv`, or `data/sqlite/malaysia.sqlite`. Always regenerate them using the build script.
3. **Follow Existing Schemas:** Keep field names (`keys`) consistent with existing entries in the target file. Use standard `state_id` codes (`01` to `16`) from `data/json/states.json`.
4. **Cite Official Sources:** Include a link to an official government, regulatory, or institutional source (e.g., BNM, LHDN, SPR, JAKIM, JPN, JPJ) in your Pull Request description.
5. **No Personal Data:** Never submit personal names, private phone numbers, or non-public records.

## How to Submit a Pull Request

1. Fork this repository and create a new branch (e.g., `fix/postcodes-selangor` or `feat/add-msic-codes`).
2. Edit the relevant dataset in `data/json/`.
3. Rebuild all distribution formats locally (requires Python 3.8+, no external dependencies):
   ```bash
   python scripts/build.py
