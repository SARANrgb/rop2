#!/usr/bin/env python3
"""Inspect RIDIRP metadata columns and label distribution."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
RIDIRP = ROOT / "Datasets" / "RIDIRP"


def find_metadata_file() -> Path | None:
    candidates = list(RIDIRP.rglob("database_info.xlsx")) + list(RIDIRP.rglob("*.xlsx")) + list(RIDIRP.rglob("*.csv"))
    for c in candidates:
        if "database" in c.name.lower() or "info" in c.name.lower():
            return c
    return candidates[0] if candidates else None


def main() -> int:
    meta = find_metadata_file()
    if not meta:
        print(f"No metadata found under {RIDIRP}")
        print("Download RIDIRP first: python scripts/download_datasets.py --dataset ridirp")
        return 1

    print(f"Metadata file: {meta}")

    try:
        import pandas as pd
    except ImportError:
        print("Install pandas: pip install pandas openpyxl")
        return 1

    if meta.suffix == ".csv":
        df = pd.read_csv(meta)
    else:
        df = pd.read_excel(meta)

    print(f"\nRows: {len(df)}")
    print(f"Columns ({len(df.columns)}):")
    for col in df.columns:
        print(f"  - {col}")

    print("\n--- Sample (first 3 rows) ---")
    print(df.head(3).to_string())

    # Attempt common label column names
    label_hints = ["stage", "zone", "plus", "rop", "diagnosis"]
    print("\n--- Potential label columns ---")
    for col in df.columns:
        lower = col.lower()
        if any(h in lower for h in label_hints):
            print(f"\n{col}:")
            print(df[col].value_counts().head(10))

    image_count = sum(1 for p in RIDIRP.rglob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".tif", ".bmp"})
    print(f"\nImages found under RIDIRP: {image_count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
