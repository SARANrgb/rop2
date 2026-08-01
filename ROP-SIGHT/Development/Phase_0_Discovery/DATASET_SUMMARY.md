# Dataset Summary — ROP-SIGHT Reconnaissance

This document lists details on each dataset expected or downloaded in the ROP-SIGHT project, compiled directly from physical file audits and metadata inspection.

---

## 1. RIDIRP (Retinal Image Dataset of Infants and ROP)

Primary training set for the ROP-SIGHT pipeline. Contains retinal fundus images of premature infants with staging, zoning, and plus disease status.

*   **Status**: DOWNLOADED (Misaligned to workspace root)
*   **Total Fundus Images**: 6,004 (Verified across nested structure and both stack folders)
*   **Patients**: 188 premature infants
*   **Metadata File**: `infant_retinal_database_info.xlsx` (located in the workspace root)
*   **Metadata Sheets**:
    *   `database`: Exam records containing series-level clinical indicators (484 rows, 9 columns)
    *   `diagnosis`: Diagnostic ID mapping sheet (14 rows, 3 columns)
    *   `plus_form`: Plus disease classification mapping (3 rows, 2 columns)
    *   `devices`: Camera/device manufacturer mapping (3 rows, 2 columns)

### Folder Structure
```text
(Workspace Root)/
├── infant_retinal_database_info.xlsx   # Metadata sheet
├── images/                             # Patient ID -> series -> image structure
│   └── images/
│       └── [001-188]/                  # Patient folder
│           └── [01-16]/                # Series folder
│               └── *.jpg               # JPEG images (e.g. 001_F_..._1.jpg)
├── images_stack/
│   └── images_stack/
│       └── *.jpg                       # Flat list of 6,004 images with burned-in captions
└── images_stack_without_captions(7)/
    └── images_stack_without_captions/
        └── *.jpg                       # Flat list of 6,004 images without captions (ideal for training)
```

### File Naming Convention
*   **Pattern**: `[PatientID]_[Sex]_GA[GestationalAge]_BW[BirthWeight]_PA[PostconceptionalAge]_DG[DiagnosisCode]_PF[PlusFormCode]_D[DeviceID]_S[SeriesID]_[ImageIndex].jpg`
*   **Example**: `001_F_GA41_BW2905_PA44_DG11_PF0_D1_S01_1.jpg`
*   **Variables**:
    *   `PatientID`: 3-digit padded patient ID (e.g., `001` to `188`)
    *   `Sex`: `F` or `M`
    *   `GestationalAge (GA)`: 2-digit gestational age in weeks (e.g., `GA41`)
    *   `BirthWeight (BW)`: Birth weight in grams (e.g., `BW2905`)
    *   `PostconceptionalAge (PA)`: Age in weeks at exam time (e.g., `PA44`)
    *   `DiagnosisCode (DG)`: Integer matching the `diagnosis` sheet (e.g., `DG11` -> Hemorrhage)
    *   `PlusFormCode (PF)`: Integer matching the `plus_form` sheet (e.g., `PF0` -> Normal)
    *   `DeviceID (D)`: Integer matching the `devices` sheet (e.g., `D1` -> Clarity RetCam 3)
    *   `SeriesID (S)`: 2-digit padded exam series number (e.g., `S01`)
    *   `ImageIndex`: Sequential number within series (e.g., `1`, `2`, `10`)

---

## 2. FARFUM-RoP

External validation set for plus disease calibration.

*   **Status**: NOT DOWNLOADED
*   **Location**: `ROP-SIGHT/Datasets/FARFUM/` (Empty folder)
*   **Total Images**: 0 (Expected: 1,533)
*   **Patients**: 0 (Expected: 68)
*   **Metadata File**: UNKNOWN (Expected: Expert annotations sheet)
*   **Folder Structure**: UNKNOWN
*   **File Naming Conventions**: UNKNOWN
*   **Camera Information**: UNKNOWN
*   **Series / Label Structure**: UNKNOWN (Expected: Normal, Pre-Plus, Plus with 5 expert consensus labels per image)

---

## 3. HVDROPDB

External test set for Explainable AI (XAI) validation and cross-camera generalization.

*   **Status**: NOT DOWNLOADED
*   **Location**: `ROP-SIGHT/Datasets/HVDROPDB/` (Empty folder)
*   **Total Images**: 0 (Expected: Hundreds)
*   **Patients**: 0
*   **Metadata File**: UNKNOWN (Expected: Pixel-level segmentation masks for optic disc, vessels, and ridges)
*   **Folder Structure**: UNKNOWN
*   **File Naming Conventions**: UNKNOWN
*   **Camera Information**: UNKNOWN (Expected: RetCam + Forus 3nethra neo)
*   **Series / Label Structure**: UNKNOWN
