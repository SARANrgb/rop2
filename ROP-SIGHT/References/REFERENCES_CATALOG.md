# Medical References Catalog

Download and store PDFs in the subfolders below. All links are open-access or publisher pages where PDFs can be obtained legally.

---

## Clinical Guidelines (Required)

Store in: `References/Clinical-Guidelines/`

| Document | Citation | Download |
|---|---|---|
| **ICROP3 Classification** | Chiang MF, et al. *Ophthalmology*. 2021;128(10):e51-e68 | [PubMed Central](https://pubmed.ncbi.nlm.nih.gov/34116951/) · [DOI PDF](https://doi.org/10.1016/j.ophtha.2021.05.031) |
| **AAP ROP Screening Guidelines** | Fierson WM. *Pediatrics*. 2018;142(6):e20183061 | [AAP Policy](https://publications.aap.org/pediatrics/article/142/6/e20183061/38604) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/30478237/) |
| **AAO ROP Preferred Practice Pattern** | AAO PPP Panel, 2023 update | [AAO Store (free login)](https://www.aao.org/education/preferred-practice-pattern/retinopathy-of-prematurity-ppp) |
| **WHO Preterm Care Guidelines** | WHO. *WHO recommendations on interventions to improve preterm birth outcomes*, 2022 | [WHO PDF](https://www.who.int/publications/i/item/9789240047338) |
| **NEI ROP Patient Guide** | National Eye Institute | [NEI Fact Sheet](https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/retinopathy-prematurity) |

---

## Classification & Staging Papers

Store in: `References/Classification-Papers/`

| Document | Citation | Download |
|---|---|---|
| **ICROP2 (historical comparison)** | International Committee for ROP. *Pediatrics*. 2005;120(4):S101-S108 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/15856831/) |
| **ETROP Study — Primary Results** | Good WV, et al. *Arch Ophthalmol*. 2003;121(12):1684-94 | [PubMed Central](https://pubmed.ncbi.nlm.nih.gov/14662586/) |
| **ETROP — Final Visual Acuity** | Good WV, et al. *Arch Ophthalmol*. 2010;128(6):663-71 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/20547953/) |
| **CRYO-ROP Trial** | Palmer EA, et al. *Ophthalmology*. 1991;98(11):1628-40 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/1800909/) |
| **ROP Epidemiology (Global)** | Blencowe H, et al. *Pediatric Research*. 2013;74(S1):35-49 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/24366462/) |
| **Third Epidemic of ROP** | Gilbert C, et al. *Pediatrics*. 2005;115(5):e518-25 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/15866836/) |

---

## Plus Disease Papers

Store in: `References/Plus-Disease-Papers/`

| Document | Citation | Download |
|---|---|---|
| **i-ROP DL (Plus Disease AI)** | Brown JM, Campbell JP, et al. *JAMA Ophthalmol*. 2018;136(7):803-810 | [PubMed Central](https://pubmed.ncbi.nlm.nih.gov/29801090/) |
| **Plus Disease Image Analysis Review** | Campbell JP, et al. *Translational Vision Science & Technology*. 2016 | [TVST](https://tvst.arvojournals.org/) — search "plus disease ROP" |
| **Inter-Observer Variability in Plus** | Various — see i-ROP consortium publications | [i-ROP Consortium](https://www.irop.org/) |
| **FARFUM-RoP Dataset Paper** | Akbari M, et al. *Scientific Data*. 2024 | [Nature](https://doi.org/10.1038/s41597-024-03897-7) |

---

## Treatment Guidelines

Store in: `References/Treatment-Guidelines/`

| Document | Citation | Download |
|---|---|---|
| **ETROP Treatment Criteria (Type 1 vs Type 2)** | Good WV, et al. *Arch Ophthalmol*. 2003 | See Classification section |
| **BEAT-ROP (Anti-VEGF vs Laser)** | Mintz-Hittner KA, et al. *Ophthalmology*. 2011;118(9):1828-36 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/21705086/) |
| **Anti-VEGF for ROP — RAINBOW Trial** | Stahl A, et al. *Lancet*. 2019;394(10208):1551-1559 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/31522845/) |
| **ICROP3 Anti-VEGF Guidance** | Included in ICROP3 paper (Section on regression/reactivation) | See ICROP3 PDF |

---

## AI & Image Quality Papers

Store in: `References/Classification-Papers/` (or create `References/AI-Papers/`)

| Document | Citation | Download |
|---|---|---|
| **Automated IQA for ROP** | Coyner AS, et al. *Ophthalmology Retina*. 2019 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/31072667/) |
| **EfficientNet** | Tan M, Le QV. *ICML*. 2019 | [arXiv](https://arxiv.org/abs/1905.11946) |
| **Grad-CAM** | Selvaraju RR, et al. *ICCV*. 2017 | [arXiv](https://arxiv.org/abs/1610.02391) |
| **Grad-CAM++** | Chattopadhay A, et al. *WACV*. 2018 | [arXiv](https://arxiv.org/abs/1710.11063) |
| **RETFound Foundation Model** | Zhou Y, et al. *Nature*. 2023 | [Nature](https://doi.org/10.1038/s41597-024-03409-7) |

---

## Download Script

Run from `scripts/` folder:

```powershell
python download_references.py
```

This downloads open-access PDFs where direct URLs are available. For paywalled papers (AAO PPP), download manually via institutional access or AAO free account.

---

## Reading Priority (First Week)

1. ICROP3 — understand zones, stages, plus disease, A-ROP
2. AAP 2018 Screening Guidelines — who to screen, when, follow-up intervals
3. ETROP Study — Type 1 vs Type 2 treatment criteria
4. i-ROP DL paper — state of the art for Plus disease AI
5. RIDIRP dataset paper — understand your training data labels

---

## File Naming Convention

```text
Clinical-Guidelines/
  ICROP3_Chiang_2021.pdf
  AAP_Screening_Fierson_2018.pdf
  WHO_Preterm_Care_2022.pdf

Plus-Disease-Papers/
  iROP_DL_Brown_2018.pdf
  FARFUM_Akbari_2024.pdf
```

Use format: `{ShortName}_{FirstAuthor}_{Year}.pdf`
