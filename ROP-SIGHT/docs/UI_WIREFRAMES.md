# UI Wireframes — Figma-Ready Specifications

Use this document to build Figma mockups before coding. Each screen includes layout dimensions, component inventory, colors, and interaction notes.

**Design system baseline:**

| Token | Value |
|---|---|
| Background | `#1a1a2e` |
| Surface / Card | `#16213e` |
| Primary accent | `#0f9bd7` |
| Success (Normal) | `#22c55e` |
| Warning (Watch) | `#eab308` |
| Urgent | `#f97316` |
| Critical | `#ef4444` |
| Text primary | `#f1f5f9` |
| Text secondary | `#94a3b8` |
| Font | Inter or Segoe UI |
| Border radius | 8px cards, 4px inputs |
| Min window size | 1280 × 800 |

---

## Screen 1: Login

**Frame size:** 1280 × 800  
**Layout:** Centered card (400 × 480)

```
┌─────────────────────────────────────────────────────────────┐
│                     [Dark full-screen bg]                    │
│                                                              │
│              ┌─────────────────────────┐                    │
│              │     [ROP-SIGHT Logo]     │                    │
│              │   Professional Edition   │                    │
│              │                         │                    │
│              │  Username  [__________] │                    │
│              │  Password  [__________] │                    │
│              │                         │                    │
│              │      [  Sign In  ]      │                    │
│              │                         │                    │
│              │  ☐ Remember this device │                    │
│              └─────────────────────────┘                    │
│                                                              │
│              v1.0 · Offline Mode Active                      │
└─────────────────────────────────────────────────────────────┘
```

**Components:** Logo, 2 text inputs, primary button, checkbox  
**Roles:** All users; role determined post-login  
**Notes:** Optional — can skip login for demo mode (Settings toggle)

---

## Screen 2: Dashboard (Home)

**Frame size:** 1280 × 800

```
┌──────────────────────────────────────────────────────────────┐
│ [≡] ROP-SIGHT PRO    Dashboard          Dr. Kumar  ⚙️  🔒   │
├────────┬─────────────────────────────────────────────────────┤
│        │  ┌──────────┐ ┌──────────┐ ┌──────────┐            │
│  Nav   │  │ + NEW    │ │ 🔍 OPEN  │ │ 📂 ALL   │            │
│        │  │ PATIENT  │ │ PATIENT  │ │ PATIENTS │            │
│ ■ Home │  └──────────┘ └──────────┘ └──────────┘            │
│   Ptnt │                                                     │
│   Rpts │  RECENT PATIENTS                                     │
│   Setg │  ┌──────────────────────────────────────────────┐   │
│        │  │ Name    │ Last Seen │ Status  │ Priority │ → │   │
│        │  │ Baby A  │ Today     │ Done    │ 🔴 Crit  │   │   │
│        │  │ Baby B  │ Today     │ Pending │ 🟡 Watch │   │   │
│        │  └──────────────────────────────────────────────┘   │
│        │  ┌─────────────────┐ ┌─────────────────────┐       │
│        │  │ TODAY           │ │ UPCOMING FOLLOW-UPS │       │
│        │  │ Screened: 8     │ │ Baby A — Tomorrow   │       │
│        │  │ Urgent: 2       │ │ Baby D — Aug 2      │       │
│        │  └─────────────────┘ └─────────────────────┘       │
└────────┴─────────────────────────────────────────────────────┘
```

**Nav sidebar:** 64px collapsed / 200px expanded  
**Quick actions:** 3 equal cards, 200 × 120px each  
**Interactions:** Click patient row → Patient Workspace

---

## Screen 3: Patient List (Browser)

```
┌──────────────────────────────────────────────────────────────┐
│ ◀ Dashboard │ PATIENTS                    [🔍 Search...    ] │
├────────┬─────────────────────────────────────────────────────┤
│  Nav   │  [All ▼] [Priority ▼] [Date ▼]     [+ New Patient] │
│        │  ┌──────────────────────────────────────────────┐   │
│        │  │ ID   │ Name  │ DOB   │ GA  │ BW   │ Pri │ → │   │
│        │  │ P001 │ Arjun │ Jul15 │ 28w │1100g │ 🔴  │   │   │
│        │  │ P002 │ Riya  │ Jul18 │ 32w │1450g │ 🟡  │   │   │
│        │  └──────────────────────────────────────────────┘   │
│        │  Showing 1–20 of 247          [◀ 1 2 3 ... ▶]       │
└────────┴─────────────────────────────────────────────────────┘
```

**Table:** Sortable columns, priority color dot in last column  
**Search:** Filter by name, MRN, ID — instant filter

---

## Screen 4: New Patient / Registration

**Layout:** Modal dialog 600 × 700 or full-page form

```
┌─ NEW PATIENT ────────────────────────────────────────────────┐
│  Demographics                                                │
│  First Name [*]  [____________]   Last Name [____________]  │
│  DOB [*]         [__/__/____]     Gender    [Male ▼]        │
│  MRN             [____________]                              │
│                                                              │
│  Birth Information                                           │
│  Gestational Age [__] wks [__] days                          │
│  Birth Weight    [____] grams                                │
│  NICU Admission  [__/__/____]                                │
│                                                              │
│  Risk Factors                                                │
│  ☐ Oxygen therapy  ☐ Ventilation  ☐ Sepsis                  │
│  ☐ IVH  ☐ RDS  ☐ Multiple gestation                         │
│                                                              │
│  Contact                                                     │
│  Mother Name [____________]  Phone [____________]            │
│                                                              │
│              [Cancel]              [Save & Continue →]         │
└──────────────────────────────────────────────────────────────┘
```

**Required fields:** First name, DOB, GA, birth weight  
**On save:** Navigate to Patient Workspace → New Session

---

## Screen 5: Patient Workspace

```
┌──────────────────────────────────────────────────────────────┐
│ ◀ Patients │ Baby Arjun │ P-001 │ 🔴 CRITICAL    [+ Session]│
├────────┬─────────────────────────────────────────────────────┤
│        │ ┌─ Demographics ─────┐ ┌─ Medical ──────────────┐  │
│        │ │ DOB: Jul 15, 2026  │ │ GA: 28w  BW: 1100g     │  │
│        │ │ Gender: Male       │ │ PMA: 32w  O₂: Yes      │  │
│        │ └────────────────────┘ └────────────────────────┘  │
│        │ SCREENING HISTORY                                    │
│        │ ┌────────────────────────────────────────────────┐ │
│        │ │ S-003 │ Jul 30 │ Stg 2 Z II Pre+ │ 🟡 │ [View] │ │
│        │ │ S-002 │ Jul 23 │ Stg 1 Z II      │ 🟢 │ [View] │ │
│        │ └────────────────────────────────────────────────┘ │
│        │ [+ New Screening]  [📄 Report]  [📤 Export]        │
└────────┴─────────────────────────────────────────────────────┘
```

---

## Screen 6: Image Upload & Quality Check

```
┌──────────────────────────────────────────────────────────────┐
│ Session S-004 │ Baby Arjun │ Step 1 of 4: Upload Images    │
├──────────────────────────────────────────────────────────────┤
│  LEFT EYE (OS)              │  RIGHT EYE (OD)              │
│  ┌────────────────────────┐ │  ┌────────────────────────┐  │
│  │                        │ │  │                        │  │
│  │   Drop images here     │ │  │   Drop images here     │  │
│  │   or [Browse Files]    │ │  │   or [Browse Files]    │  │
│  │                        │ │  │                        │  │
│  └────────────────────────┘ │  └────────────────────────┘  │
│  Thumbnails: [img1✅] [img2⚠️] │  Thumbnails: [img1✅]        │
│                                                              │
│  Quality: OS ✅ Pass (82)  │  OD ⚠️ Warning (58) — blurry   │
│                                                              │
│                    [Back]        [Run AI Analysis →]         │
└──────────────────────────────────────────────────────────────┘
```

**Drag-drop zone:** Dashed border, highlight on hover  
**Quality badge:** Green/Yellow/Red with numeric score

---

## Screen 7: Image Viewer (Full)

```
┌──────────────────────────────────────────────────────────────┐
│ Toolbar: [🔍+][🔍-][↻][W/L][1:1][A Heatmap][H Histogram]     │
├──────────────────────────────────────────────┬───────────────┤
│                                              │  Metadata     │
│                                              │  1600×1200    │
│           [ Main image canvas ]              │  RetCam       │
│           with optional heatmap              │  Jul 30 2026  │
│           overlay (opacity slider)           │               │
│                                              │  Quality: 82  │
├──────────────────────────────────────────────┤               │
│ [thumb1][thumb2][thumb3][thumb4]             │  Adjustments  │
│                                              │  Brightness ──│
│                                              │  Contrast ────│
│                                              │  Heatmap 80% ─│
└──────────────────────────────────────────────┴───────────────┘
```

**Canvas:** Minimum 60% of window width  
**Heatmap toggle:** Key `A` — Jet colormap overlay  
**Comparison mode (v2):** Split view OD | OS

---

## Screen 8: AI Results

```
┌──────────────────────────────────────────────────────────────┐
│ AI ANALYSIS — Session S-004                                  │
├──────────────────────────────────────────────────────────────┤
│  LEFT EYE (OS)                                               │
│  ┌─────────────┐  ┌─────────────┐   Stage:    2  (87%)     │
│  │  Original   │  │  Heatmap    │   Zone:     II (91%)     │
│  │             │  │  overlay    │   Plus:     Pre-Plus ⚠️   │
│  └─────────────┘  └─────────────┘   Priority: 🟡 WATCH      │
│                                                              │
│  DOCTOR REVIEW                                               │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ Clinical notes...                                      │  │
│  └────────────────────────────────────────────────────────┘  │
│  ☐ Confirm AI findings   ☐ Modify: Stage[▼] Zone[▼] Plus[▼] │
│                                                              │
│  FOLLOW-UP: Re-examine in 1 week → Aug 6, 2026              │
│                                                              │
│  [🔄 Re-analyze]  [💾 Save]  [📄 Generate Report →]         │
└──────────────────────────────────────────────────────────────┘
```

**Confidence bars:** Horizontal progress bars next to each prediction  
**Modify dropdowns:** Pre-filled with AI values; doctor overrides

---

## Screen 9: Report Preview

```
┌──────────────────────────────────────────────────────────────┐
│ REPORT PREVIEW                              [Print] [Export] │
├──────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────────┐│
│  │ [Hospital Logo]     ROP SCREENING REPORT    RPT-00123   ││
│  │ Baby Arjun │ GA 28w │ Jul 30, 2026                       ││
│  │ [Fundus OS]  [Heatmap OS]  [Fundus OD]  [Heatmap OD]   ││
│  │ Diagnosis: Stage 2, Zone II, Pre-Plus                   ││
│  │ Follow-up: Aug 6, 2026                                  ││
│  │ ⚠️ AI-assisted — physician verified                       ││
│  │ [QR Code]  Dr. Kumar _______________                    ││
│  └────────────────────────────────────────────────────────┘│
└──────────────────────────────────────────────────────────────┘
```

**PDF preview:** Embedded scrollable PDF or HTML preview  
**Export:** Save to `data/reports/` + optional print dialog

---

## Screen 10: Settings

```
┌──────────────────────────────────────────────────────────────┐
│ SETTINGS                                                     │
├────────┬─────────────────────────────────────────────────────┤
│ General│  Hospital Name    [________________________]       │
│ Account│  Logo               [Upload...]                     │
│ AI     │  Confidence threshold  [====●====] 0.75            │
│ Display│  Theme: ● Dark  ○ Light                             │
│ Backup │  Auto-backup: ☑ Daily  Path: [Browse...]           │
│ About  │  Version 1.0.0 · Model v1.0 · Offline              │
└────────┴─────────────────────────────────────────────────────┘
```

**Tabs:** General, Account, AI, Display, Backup, About

---

## Figma Build Instructions

1. Create Figma file: `ROP-SIGHT-UI-v1`
2. Set up design tokens page (colors, typography, spacing)
3. Build components: Button, Input, Badge (priority), Table row, Nav item
4. Create 10 frames matching sizes above
5. Link frames with prototype flows:
   - Login → Dashboard → New Patient → Workspace → Upload → AI Results → Report
6. Export component specs for PySide6 QSS theming

**Prototype flow (7 clicks to report):**

```text
Dashboard → New Patient → Save → Upload Images → Run AI → Save Session → Generate Report
```

---

## Accessibility Notes

- Minimum touch target: 44 × 44 px for NICU tablet use
- Support 125% and 150% Windows display scaling
- Priority colors must not be the only indicator — always include text label
- Keyboard: Tab through forms; Enter to submit; Esc to cancel dialogs
