# Schema Discovery — ROP-SIGHT Database Sheet Metadata

This document presents the detailed schemas extracted directly from `infant_retinal_database_info.xlsx` using Pandas.

---

## 1. Sheet: `database`
This is the primary metadata sheet mapping patients and exams (series) to demographic and clinical indicators.

*   **Shape**: 484 rows, 9 columns
*   **Null Counts**: 0 nulls across all columns (100% complete)

### Columns Specification

| Column Name | Data Type (Pandas) | Nulls | Unique Count | Sample Values | Notes / Mapping |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ID` | `int64` | 0 | 188 | `[1, 2, 3, 4, 5]` | Patient ID |
| `SEX` | `str` | 0 | 2 | `['F', 'M']` | Patient Gender |
| `GESTATIONAL AGE (GA)` | `int64` | 0 | 19 | `[41, 40, 31, 39, 38]` | Gestational Age in weeks |
| `BIRTH WEIGHT (BW)` | `int64` | 0 | 130 | `[2905, 4040, 3950, 3760, 3400]` | Birth Weight in grams |
| `POSTCONCEPTUAL AGE (PA)`| `float64` | 0 | 155 | `[44.0, 47.0, 50.0, 41.0, 43.28]` | Postmenstrual Age (weeks) |
| `DIAGNOSIS CODE (DG)` | `int64` | 0 | 11 | `[11, 10, 0, 9, 2]` | Matches `DIAGNOSIS_ID` in `diagnosis` |
| `PLUS FORM (PF)` | `int64` | 0 | 2 | `[0, 2]` | Matches `PLUS FORM ID` in `plus_form` |
| `DEVICE (D)` | `int64` | 0 | 3 | `[1, 2, 3]` | Matches `DEVICE ID` in `devices` |
| `SERIE NUMBER (S)` | `int64` | 0 | 16 | `[1, 2, 3, 4, 5]` | Series ID for longitudinal exams |

### Distribution Audits
*   **Plus Disease (`PLUS FORM (PF)`) Counts**:
    *   `0` (Normal): **463** rows
    *   `2` (Plus): **21** rows
    *   `1` (Pre-Plus): **0** rows (Completely missing from dataset!)
*   **Diagnosis Code (`DIAGNOSIS CODE (DG)`) Counts**:
    *   `0` (Physiological): **278** rows
    *   `11` (Hemorrhage): **90** rows
    *   `3` (ROP Stage 2): **28** rows
    *   `9` (Status Post ROP): **27** rows
    *   `2` (ROP Stage 1): **16** rows
    *   `8` (Aggressive Posterior ROP - AP-ROP): **16** rows
    *   `13` (Toxoplasma): **9** rows
    *   `12` (Hypoplasia n.II): **7** rows
    *   `1` (ROP Stage 0): **5** rows
    *   `10` (Hamartoms): **4** rows
    *   `4` (ROP Stage 3): **4** rows
    *   `5`, `6`, `7` (ROP Stage 4A, 4B, 5): **0** rows (Completely missing from dataset!)

---

## 2. Sheet: `diagnosis`
This sheet provides the code lookup for the diagnosis values in the database.

*   **Shape**: 14 rows, 3 columns

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `DIAGNOSIS` | `str` | Text identifier (e.g. `physiological`, `ROP 0`, `ROP 1`) |
| `DIAGNOSIS_ID` | `int64` | ID value corresponding to `DG` (range `0` to `13`) |
| `DESCRIPTION` | `str` | Clinical descriptor (e.g. `retinopathy of prematurity stage 0`) |

---

## 3. Sheet: `plus_form`
This sheet provides lookup mapping for plus disease severity.

*   **Shape**: 3 rows, 2 columns

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `PLUS FORM` | `str` | Text identifier (`normal`, `pre-plus`, `plus`) |
| `PLUS FORM ID` | `int64` | ID corresponding to `PF` (values `0`, `1`, `2`) |

---

## 4. Sheet: `devices`
This sheet provides lookup mapping for imaging hardware.

*   **Shape**: 3 rows, 2 columns

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `DEVICE` | `str` | Device name (`Clarity RetCam 3`, `Phoenix ICON`, `Natus RetCam Envision`) |
| `DEVICE ID` | `int64` | ID corresponding to `D` (values `1`, `2`, `3`) |

---

## 5. Potential Normalization & Training Challenges

1.  **Fractional Age Truncation**: Postconceptional Age (`PA`) is recorded in the Excel sheet as floats (e.g. `43.285714285714285` representing fractional days/weeks), but in fundus image filenames, it is truncated to integers (e.g. `PA43`). Splitting pipelines and custom datasets must account for this mismatch when mapping image paths to database indices.
2.  **Missing Staging Classes**: Staging labels `5`, `6`, and `7` (corresponding to Stages 4A, 4B, and 5) have **zero** occurrences in the database records. The model cannot be trained to classify severe stages 4 or 5 directly using this dataset without external augmentation or merging.
3.  **Missing Pre-Plus Class**: The `Pre-Plus` class (ID 1) has **zero** occurrences in the database. FARFUM-RoP (which contains expert pre-plus labels) will be essential for external validation and calibration of the plus disease classifier.
4.  **Non-ROP Pathologies**: Diagnosis codes `10` (hamartoms), `11` (hemorrhage), `12` (hypoplasia n.II), and `13` (toxoplasma) are non-ROP diagnoses. For standard ROP staging, they must be quarantined into a dedicated `abnormal_cases/` split rather than deleted, preserving their utility for OOD detection, open-set recognition, or clinical abnormality classification.
