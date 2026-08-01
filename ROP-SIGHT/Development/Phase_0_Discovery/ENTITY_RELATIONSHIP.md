# Entity Relationship Discovery — ROP-SIGHT Database Layout

This document defines the structural entities and relationships discovered within the RIDIRP dataset by auditing the metadata spreadsheet and physical file layout.

---

## 1. Entity Definitions & Quantities

*   **Patient (Entity)**: A unique premature infant.
    *   **Identified by**: `ID` column in the database sheet.
    *   **Total Count**: **188** unique patients (IDs `1` to `188`).
    *   **Attributes**: `SEX`, `GESTATIONAL AGE (GA)`, `BIRTH WEIGHT (BW)`.
*   **Visit / Examination (Entity)**: A clinical exam session for a patient at a specific age.
    *   **Identified by**: The combination of `ID` and Postconceptional Age (`PA`).
    *   **Total Count**: **484** unique visits across all patients.
    *   **Longitudinal Tracking**: Patients are monitored over time, resulting in **1 to 16 visits per patient**.
*   **Series (Entity)**: A folder-level collection of fundus images captured during a single visit.
    *   **Identified by**: Sequential folders `01`, `02`... under the patient directory on disk.
    *   **Total Count**: **484** physical series folders on disk.
    *   **Database Discrepancy**: There is a structural mismatch between the database sheet and the folders on disk for **17 patients** (see Section 3).
*   **Image (Entity)**: Individual retinal fundus photographs.
    *   **Identified by**: Filenames ending in `.jpg`.
    *   **Total Count**: **6,004** JPEGs.
    *   **Images per Series**: Ranges from **2 to 58** images per series (average: **12.40** images).
*   **Device / Camera (Entity)**: The imaging hardware used.
    *   **Identified by**: `DEVICE (D)` column mapping to the `devices` sheet.
    *   **Total Count**: **3** unique devices:
        1.  Clarity RetCam 3 (231 visits)
        2.  Phoenix ICON (190 visits)
        3.  Natus RetCam Envision (63 visits)
*   **Eye (Left OS vs. Right OD) (Entity)**:
    *   **Status**: **UNKNOWN** in filenames and database schemas.
    *   **Evidence**: There are no columns indicating Left/Right eye in any Excel sheet, and there are no `OD` or `OS` indicators in the filename structure. Eye designation cannot be determined from the database or filenames.

---

## 2. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    PATIENT ||--o{ VISIT : undergoes
    VISIT ||--|| SERIES : "represented by"
    SERIES ||--|{ IMAGE : contains
    VISIT }|--|| DEVICE : "captured using"

    PATIENT {
        int ID PK
        string SEX
        int GESTATIONAL_AGE_GA
        int BIRTH_WEIGHT_BW
    }

    VISIT {
        int ID FK
        float POSTCONCEPTUAL_AGE_PA
        int DIAGNOSIS_CODE_DG
        int PLUS_FORM_PF
        int DEVICE_D FK
    }

    SERIES {
        int ID FK
        int SERIE_NUMBER_S
        string FOLDER_PATH
    }

    IMAGE {
        string FILENAME PK
        int IMAGE_INDEX
    }

    DEVICE {
        int DEVICE_ID PK
        string DEVICE_NAME
    }
```

---

## 3. Discrepancy Audit: Duplicate Series in Metadata

A physical audit of folders on disk versus the database sheet revealed a **data entry error in the metadata spreadsheet** affecting **17 patients**. 

### The Mismatch
In the database sheet, these 17 patients have duplicated `SERIE NUMBER (S)` values across different visits (PAs). However, on disk, the folders are correctly sequential (`01`, `02`, `03`...), and the filenames follow the sequential series numbering.

### Examples of Database Duplicate Series:
*   **Patient 144**:
    *   *Database records*: Has two entries, both marked as series `S=2` (at `PA=32.14` and `PA=34.28`).
    *   *Disk structure*: Stored in folders `01` (filenames contain `S01` and `PA32`) and `02` (filenames contain `S02` and `PA34`).
*   **Patient 146**:
    *   *Database records*: Has four entries, all marked as series `S=4` (at `PA=34.42`, `PA=35.28`, `PA=36.00`, and `PA=37.00`).
    *   *Disk structure*: Stored in folders `01` (S01, PA34), `02` (S02, PA35), `03` (S03, PA36), and `04` (S04, PA37).

### Affected Patients List (17 total):
`144`, `146`, `157`, `158`, `162`, `163`, `164`, `166`, `171`, `176`, `179`, `181`, `185`, `188` (and three others with similar sequential folder shifts).

### Impact on Normalization
A naive split or mapping on `(ID, S)` will fail or produce duplicate keys. Preprocessing and auditing scripts must match records by `(ID, PA)` mapping to filenames rather than `(ID, S)`.
