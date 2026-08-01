#!/usr/bin/env python3
"""
ROP-SIGHT Dataset Download Helper

Downloads public ROP datasets into Datasets/ subfolders.
Requires: pip install kaggle requests tqdm

Usage:
  python download_datasets.py --dataset ridirp
  python download_datasets.py --dataset farfum
  python download_datasets.py --dataset hvdropdb
  python download_datasets.py --all
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASETS = ROOT / "Datasets"
MANIFEST = DATASETS / "Metadata" / "download_manifest.json"

DATASET_CONFIG = {
    "ridirp": {
        "name": "RIDIRP",
        "dest": DATASETS / "RIDIRP",
        "method": "kaggle",
        "kaggle_slug": "jananowakova/retinal-image-dataset-of-infants-and-rop",
        "expected_images": 6004,
        "size_gb": 2.4,
        "notes": "Primary training set. Also on Figshare collection 6626162.",
    },
    "farfum": {
        "name": "FARFUM-RoP",
        "dest": DATASETS / "FARFUM",
        "method": "manual",
        "url": "https://figshare.com/collections/_/6721269",
        "expected_images": 1533,
        "size_gb": 0.4,
        "notes": "Download manually from Figshare. Requires browser.",
    },
    "hvdropdb": {
        "name": "HVDROPDB",
        "dest": DATASETS / "HVDROPDB",
        "method": "manual",
        "url": "https://doi.org/10.17632/xw5xc7xrmp.3",
        "expected_images": 500,
        "size_gb": 0.2,
        "notes": "Download from Mendeley Data. May require free account.",
    },
}


def log(msg: str) -> None:
    print(f"[ROP-SIGHT] {msg}")


def save_manifest(entry: dict) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    data = {"downloads": []}
    if MANIFEST.exists():
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    data["downloads"] = [d for d in data.get("downloads", []) if d.get("dataset") != entry["dataset"]]
    data["downloads"].append(entry)
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    MANIFEST.write_text(json.dumps(data, indent=2), encoding="utf-8")


def has_kaggle() -> bool:
    return shutil.which("kaggle") is not None


def download_kaggle(slug: str, dest: Path) -> bool:
    dest.mkdir(parents=True, exist_ok=True)
    log(f"Downloading from Kaggle: {slug}")
    log("Ensure ~/.kaggle/kaggle.json is configured (Kaggle API token)")
    cmd = ["kaggle", "datasets", "download", "-d", slug, "-p", str(dest), "--unzip"]
    try:
        subprocess.run(cmd, check=True)
        return True
    except subprocess.CalledProcessError as e:
        log(f"Kaggle download failed: {e}")
        return False
    except FileNotFoundError:
        log("Kaggle CLI not found. Install: pip install kaggle")
        return False


def count_images(folder: Path) -> int:
    exts = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp"}
    return sum(1 for p in folder.rglob("*") if p.suffix.lower() in exts)


def download_dataset(key: str) -> bool:
    cfg = DATASET_CONFIG[key]
    dest: Path = cfg["dest"]
    dest.mkdir(parents=True, exist_ok=True)

    log(f"=== {cfg['name']} ===")

    if cfg["method"] == "kaggle":
        if not has_kaggle():
            log("Kaggle CLI missing. Install with: pip install kaggle")
            log(f"Manual alternative: https://www.kaggle.com/datasets/{cfg['kaggle_slug']}")
            return False
        ok = download_kaggle(cfg["kaggle_slug"], dest)
    else:
        log(f"Manual download required: {cfg['url']}")
        log(f"Extract contents to: {dest}")
        log("Re-run verify after placing files.")
        ok = False

    image_count = count_images(dest) if dest.exists() else 0
    entry = {
        "dataset": key,
        "name": cfg["name"],
        "dest": str(dest),
        "downloaded_at": datetime.now(timezone.utc).isoformat(),
        "method": cfg["method"],
        "image_count": image_count,
        "expected_images": cfg["expected_images"],
        "verified": image_count >= cfg["expected_images"] * 0.9,
        "notes": cfg["notes"],
    }
    save_manifest(entry)

    if image_count > 0:
        log(f"Found {image_count} images in {dest}")
    return ok or image_count > 0


def verify_all() -> None:
    log("=== Verification ===")
    for key, cfg in DATASET_CONFIG.items():
        dest = cfg["dest"]
        count = count_images(dest) if dest.exists() else 0
        expected = cfg["expected_images"]
        status = "OK" if count >= expected * 0.9 else "INCOMPLETE"
        log(f"{cfg['name']}: {count}/{expected} images — {status}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Download ROP-SIGHT datasets")
    parser.add_argument("--dataset", choices=list(DATASET_CONFIG.keys()))
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    if args.verify:
        verify_all()
        return 0

    if args.all:
        for key in DATASET_CONFIG:
            download_dataset(key)
        verify_all()
        return 0

    if args.dataset:
        download_dataset(args.dataset)
        verify_all()
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
