# Project File Tree — ROP-SIGHT Discovery

This document details the exact files and directories currently present in the workspace. It highlights misaligned folders, duplicate files, and empty placeholders.

## Workspace Directory Tree (`d:\New Folder(1)\rop`)

```text
d:\New Folder(1)\rop\
├── ROP-SIGHT/                          # Core Project Folder
│   ├── Datasets/                       # Target folder for raw datasets
│   │   ├── FARFUM/                     # [EMPTY] Validation set placeholder
│   │   ├── HVDROPDB/                   # [EMPTY] Zero-shot XAI set placeholder
│   │   ├── Kaggle/                     # [EMPTY] Kaggle mirror placeholder
│   │   ├── Metadata/                   # Dataset manifests and catalogs
│   │   │   ├── DATASET_CATALOG.md      # Master reference catalog
│   │   │   └── download_manifest.json  # Download tracking manifest
│   │   └── RIDIRP/                     # [EMPTY] Primary dataset placeholder (Files misaligned to root)
│   ├── References/                     # Target folder for medical literature
│   │   ├── Classification-Papers/      # [EMPTY]
│   │   ├── Clinical-Guidelines/        # [EMPTY]
│   │   ├── Plus-Disease-Papers/        # [EMPTY]
│   │   ├── REFERENCES_CATALOG.md       # Medical papers catalog
│   │   └── Treatment-Guidelines/       # [EMPTY]
│   ├── Research/                       # Competitive study files
│   │   ├── Competitive-Analysis/       # [EMPTY] Matrix output folder
│   │   ├── Software-Screenshots/       # [EMPTY] Figma reference screenshots
│   │   └── SOFTWARE_STUDY.md           # Commercial software analysis guide
│   ├── design/
│   │   └── wireframes/                 # [EMPTY] UI design spec output folder
│   ├── docs/                           # Product and system documentation
│   │   ├── AI_TASK_DEFINITION.md       # ML task scope and metrics
│   │   ├── FOUNDATION_CHECKLIST.md     # Phase 1 setup tracker
│   │   ├── PRD.md                      # Product Requirements Document
│   │   ├── RESEARCH_REPORT.md          # Scientific literature summary
│   │   ├── TRAINING_DATASET_PREP.md    # Preprocessing and splitting guide
│   │   └── UI_WIREFRAMES.md            # Figma-ready screens spec
│   ├── scripts/                        # Utility scripts
│   │   ├── download_datasets.ps1       # PS download pipeline
│   │   ├── download_datasets.py        # Python download helper
│   │   ├── inspect_ridirp_labels.py    # Python metadata label inspector
│   │   └── requirements.txt            # Prep-phase python requirements
│   └── training/                       # ML pipeline splits and cache
│       ├── processed/                  # [EMPTY] Normalized image folder
│       ├── raw/                        # [EMPTY] Symlink raw images folder
│       └── splits/                     # [EMPTY] Train/Val/Test CSV split logs
│
│   # --- ROOT-LEVEL DUPLICATES & MISALIGNED DATASETS ---
├── ROP_SIGHT_PRD.md                    # [DUPLICATE] Identical copy of ROP-SIGHT/docs/PRD.md
├── ROP_SIGHT_RESEARCH_REPORT.md        # [DUPLICATE] Identical copy of ROP-SIGHT/docs/RESEARCH_REPORT.md
├── infant_retinal_database_info.xlsx   # [MISALIGNED] RIDIRP metadata (should be in Datasets/RIDIRP/)
├── images/                             # [MISALIGNED] RIDIRP nested images (should be in Datasets/RIDIRP/)
│   └── images/
│       ├── 001/ ... 188/               # Patient folders (188 premature infants)
│       │   └── 01/ ... 16/             # Series folders per exam
│       │       └── *.jpg               # Retinal images (total 6,004 nested)
├── images_stack/                       # [MISALIGNED] RIDIRP flat image files
│   └── images_stack/
│       └── *.jpg                       # 6,004 flat fundus images with burned-in captions
└── images_stack_without_captions(7)/   # [MISALIGNED] RIDIRP flat image files without captions
    └── images_stack_without_captions/
        └── *.jpg                       # 6,004 flat fundus images without burned-in captions
```

## Key Findings

1. **Misaligned Dataset Extraction**: The entire RIDIRP dataset (comprising `images/`, `images_stack/`, `images_stack_without_captions(7)/`, and `infant_retinal_database_info.xlsx`) was extracted in the workspace root (`d:\New Folder(1)\rop\`) instead of the designated `d:\New Folder(1)\rop\ROP-SIGHT\Datasets\RIDIRP/` directory.
2. **Duplicate Documentation**: Duplicate copies of `PRD.md` and `RESEARCH_REPORT.md` are located at the root level of the workspace, cluttering the clean repository layout.
3. **Empty Folders**: Core reference folders, competitive screenshots, design folders, and training output folders are created but completely empty, awaiting the next phases of development.
