# Filename Decoder — ROP-SIGHT Filename Specification

This document defines the official filename specification for the RIDIRP dataset images, verified against the database metadata.

---

## 1. Filename Pattern

Every image file in the RIDIRP dataset stack follows this exact naming format:

```text
[PatientID]_[Sex]_GA[GA]_BW[BW]_PA[PA]_DG[DG]_PF[PF]_D[Device]_S[Series]_[ImageIndex].jpg
```

### Example Breakdown
File: `001_F_GA41_BW2905_PA44_DG11_PF0_D1_S01_1.jpg`

| Part | Meaning | Verified? | Details / Mapping |
| :--- | :--- | :--- | :--- |
| `001` | Patient ID | ✅ Yes | 3-digit padded integer matching `ID` column in metadata. |
| `F` | Sex | ✅ Yes | `F` (Female) or `M` (Male) matching `SEX` column in metadata. |
| `GA41` | Gestational Age | ✅ Yes | `GA` prefix + Gestational age in weeks. Matches `GESTATIONAL AGE (GA)`. |
| `BW2905`| Birth Weight | ✅ Yes | `BW` prefix + Birth weight in grams. Matches `BIRTH WEIGHT (BW)`. |
| `PA44` | Postmenstrual Age| ✅ Yes | `PA` prefix + age in weeks. Rounded to nearest integer from `POSTCONCEPTUAL AGE (PA)` (see Section 2). |
| `DG11` | Diagnosis Code | ✅ Yes | `DG` prefix + Diagnosis ID. Matches `DIAGNOSIS CODE (DG)`. |
| `PF0` | Plus Form | ✅ Yes | `PF` prefix + Plus Form ID. Matches `PLUS FORM (PF)`. |
| `D1` | Device | ✅ Yes | `D` prefix + Device ID. Matches `DEVICE (D)`. |
| `S01` | Series | ✅ Yes | `S` prefix + 2-digit padded series folder index. |
| `1` | Image Index | ✅ Yes | Sequential number within series (e.g. `1`, `2`, `10`). |

---

## 2. Extraction & Mapping Rules

### Postconceptional Age (PA) Rounding
*   **Observation**: In the Excel sheet, `POSTCONCEPTUAL AGE (PA)` is recorded as a float (e.g., `40.57142857142857` or `43.285714285714285`).
*   **Rule**: Filenames use the mathematically rounded integer of this value.
    *   `40.5714` rounds to `41` → `PA41`
    *   `43.2857` rounds to `43` → `PA43`
    *   `32.1428` rounds to `32` → `PA32`

### Diagnosis Code (DG) Mapping
Matches `DIAGNOSIS_ID` in the `diagnosis` sheet:
*   `DG0`: Physiological state
*   `DG1`: ROP Stage 0
*   `DG2`: ROP Stage 1
*   `DG3`: ROP Stage 2
*   `DG4`: ROP Stage 3
*   `DG8`: Aggressive Posterior ROP (AP-ROP)
*   `DG9`: Status post ROP
*   `DG10`: Hamartoms
*   `DG11`: Hemorrhage
*   `DG12`: Hypoplasia n.II
*   `DG13`: Toxoplasma
*   *(Note: DG5, DG6, DG7 representing Stage 4A, 4B, and 5 do not exist in the files)*

### Plus Form (PF) Mapping
Matches `PLUS FORM ID` in the `plus_form` sheet:
*   `PF0`: Normal (No Plus)
*   `PF2`: Plus disease
*   *(Note: PF1 representing Pre-Plus does not exist in the files)*

### Device ID (D) Mapping
Matches `DEVICE ID` in the `devices` sheet:
*   `D1`: Clarity RetCam 3
*   `D2`: Phoenix ICON
*   `D3`: Natus RetCam Envision

---

## 3. Regular Expression Parser (Python)

To programmatically parse and validate filenames during dataset loading, use the following regex pattern:

```python
import re

filename = "001_F_GA41_BW2905_PA44_DG11_PF0_D1_S01_1.jpg"
pattern = r"^(\d{3})_([FM])_GA(\d{2})_BW(\d{3,4})_PA(\d{2})_DG(\d{1,2})_PF([02])_D([123])_S(\d{2})_(\d+)\.jpg$"

match = re.match(pattern, filename)
if match:
    metadata = {
        "patient_id": int(match.group(1)),
        "sex": match.group(2),
        "ga_weeks": int(match.group(3)),
        "bw_grams": int(match.group(4)),
        "pa_weeks": int(match.group(5)),
        "diagnosis_code": int(match.group(6)),
        "plus_code": int(match.group(7)),
        "device_id": int(match.group(8)),
        "series_id": int(match.group(9)),
        "image_index": int(match.group(10))
    }
```
