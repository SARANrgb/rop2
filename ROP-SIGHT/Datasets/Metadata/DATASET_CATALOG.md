# ROP-SIGHT Dataset Catalog

Master reference for all public ROP datasets used in this project.

---

## Primary Datasets

### 1. RIDIRP — Retinal Image Dataset of Infants and ROP

| Field | Value |
|---|---|
| **Folder** | `Datasets/RIDIRP/` |
| **Images** | 6,004 |
| **Patients** | 188 premature infants |
| **Labels** | ROP stage, zone, plus disease, patient metadata (GA, BW, diagnosis codes) |
| **Cameras** | RetCam 3, RetCam Envision, Phoenix ICON |
| **Size** | ~2.4 GB (compressed) |
| **License** | CC BY 4.0 (non-commercial research) |
| **DOI** | [10.1038/s41597-024-03409-7](https://doi.org/10.1038/s41597-024-03409-7) |
| **Role in project** | **Primary training set** |

**Download sources (pick one):**

| Source | URL |
|---|---|
| Figshare (official) | https://springernature.figshare.com/collections/Retinal_Image_Dataset_of_Infants_and_Retinopathy_of_Prematurity_2/6626162 |
| Kaggle (mirror) | https://www.kaggle.com/datasets/jananowakova/retinal-image-dataset-of-infants-and-rop |
| GitHub (metadata + tools) | https://github.com/JanaNowakova/Retinal-Image-Dataset-of-Infants-and-ROP |

**Folder layout after download:**

```text
RIDIRP/
├── images/                          # Patient ID → series → images
├── images_stack/                    # All images flat
├── images_stack_without_captions/   # Flat, no burned-in captions
├── database_info.xlsx               # Patient metadata
└── database_retinal_database_info.csv
```

**Subset — COph100 (registration, optional):**

- 491 image pairs for progression tracking
- Figshare: https://doi.org/10.6084/m9.figshare.27061084

---

### 2. FARFUM-RoP

| Field | Value |
|---|---|
| **Folder** | `Datasets/FARFUM/` |
| **Images** | 1,533 |
| **Patients** | 68 |
| **Labels** | Normal / Pre-Plus / Plus (5 expert annotations per image) |
| **License** | CC BY 4.0 |
| **DOI** | [10.1038/s41597-024-03897-7](https://doi.org/10.1038/s41597-024-03897-7) |
| **Role in project** | **Validation set** (especially Plus/Pre-Plus boundary) |

**Download:**

| Source | URL |
|---|---|
| Figshare | https://figshare.com/collections/_/6721269 |

---

### 3. HVDROPDB

| Field | Value |
|---|---|
| **Folder** | `Datasets/HVDROPDB/` |
| **Images** | Hundreds (multi-modal) |
| **Labels** | Pixel-level segmentation: optic disc, vessels, demarcation lines/ridges |
| **Cameras** | RetCam + Forus 3nethra neo |
| **License** | CC BY 4.0 / CC0 |
| **DOI** | [10.1016/j.dib.2023.109839](https://doi.org/10.1016/j.dib.2023.109839) |
| **Role in project** | **Test set for XAI** + cross-camera generalization |

**Download:**

| Source | URL |
|---|---|
| Mendeley Data | https://doi.org/10.17632/xw5xc7xrmp.3 |
| Data in Brief article | https://www.sciencedirect.com/science/article/pii/S2352340923009010 |

---

## Kaggle Collections

| Dataset | URL | Notes |
|---|---|---|
| RIDIRP (mirror) | https://www.kaggle.com/datasets/jananowakova/retinal-image-dataset-of-infants-and-rop | Same as primary; easiest via `kaggle datasets download` |
| Search: "retinopathy prematurity" | https://www.kaggle.com/search?q=retinopathy+prematurity | Most results are RIDIRP re-uploads |

> **Warning:** True standalone ROP datasets on Kaggle are rare due to infant privacy laws. Verify source before using any re-upload.

---

## Private Datasets (Reference Only — Not Downloadable)

| Dataset | Size | Access |
|---|---|---|
| i-ROP Consortium | 100K+ images | IRB / data-sharing agreement |
| KIDROP (India) | 168K+ images | Institutional only |
| DeepROP | 36K+ images | Chinese hospital collaborations |

---

## Recommended Split Strategy

```
RIDIRP (6,004)  ──►  Train 70% / Val 15% / Test 15%  (patient-level split)
FARFUM-RoP      ──►  External validation (Plus disease calibration)
HVDROPDB        ──►  Zero-shot XAI + cross-camera test
```

**Critical:** Split by **patient ID**, not by image, to prevent data leakage.

---

## Verification Checklist

After download, confirm:

- [ ] RIDIRP: 6,004 images present
- [ ] RIDIRP: `database_info.xlsx` or CSV metadata loads
- [ ] FARFUM: 1,533 images + expert annotation files
- [ ] HVDROPDB: images + segmentation masks
- [ ] SHA256 checksums recorded in `download_manifest.json`

Run: `python scripts/verify_datasets.py`

---

## Storage Estimates

| Dataset | Compressed | Extracted |
|---|---|---|
| RIDIRP | ~2.4 GB | ~3.5 GB |
| FARFUM-RoP | ~400 MB | ~600 MB |
| HVDROPDB | ~200 MB | ~500 MB |
| **Total** | **~3 GB** | **~4.6 GB** |

Plan for **10 GB free disk** including processed training copies.
