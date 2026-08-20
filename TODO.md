# Soul Blueprint Matrix — Complete Task & Feature Roadmap (TODO.md)

This document tracks all completed work items and features for the **Soul Blueprint Matrix** application, organized into three clear sections:
1. **Completed Core Features & Enhancements**
2. **Tracey's Feedback & PDF Report Generator Implementations**
3. **Innovative Nika Methodology Features**

---

## ✅ SECTION 1: Completed Core Features & Enhancements

- [x] **1. DOB Input Bar Relocation to Top of Chart**
  - Repositioned client name and birth date input fields (`Single Reading` & `Compatibility Reading`) to the **top of the screen**, above the SVG Matrix chart container.
- [x] **2. Soul Potential Calculation Nodes (U1, U2, U3)**
  - Added new calculation nodes:
    - `U1`: Higher Soul Potential 1 (`A + B`)
    - `U2`: Higher Soul Potential 2 (`C + D`)
    - `U3`: Combined Soul Synthesis (`U1 + U2`)
  - Created a dedicated **Soul Potentials** derived table panel beneath the chart.
- [x] **3. Dual Database Switcher (⚡ LIVE vs. 🔮 Deep Dive)**
  - Added top navigation button to toggle between **`⚡ LIVE Mode`** (`interpretations.csv`) and **`🔮 Deep Dive`** (`interpretations_deep.csv`) without page reloads.
  - Synchronized real-time database mode badge to the pop-out Script Board over `BroadcastChannel`.
- [x] **4. Emotional Closeness Nodes (Points O, P, OP — Nika Ch. 3.7 / Page 509)**
  - Aligned calculations for feelings and closeness:
    - `O`: Material Emotional Closeness / Optimal Niche (`A2 + E`)
    - `P`: Spiritual Emotional Closeness (`B2 + E`)
    - `OP`: Emotional Closeness Synthesis (`O + P`)
  - Created a dedicated **Emotional Closeness** table panel beneath the chart.
- [x] **5. Interpretation Board Heading Styling Simplification**
  - Redesigned card headings in both `soul_matrix.html` and `script_board.html` with left-border color accents (`border-left: 3px solid`), gold bullet indicators (`h3::before`), Raleway typography, and subtle hover glows.
- [x] **6. Automated Versioned Build & Release Script**
  - Upgraded `tools/package_release.py` and `build_release.bat` to automatically compile Excel database sheets and bundle versioned ZIP archives (`SoulMatrix_v1.2.0_Latest.zip`).

---

## ✅ SECTION 2: Tracey's Feedback & PDF Generator Implementations

- [x] **7. High-Contrast Text for Formulas & Position Labels**
  - Brightened font colors (`#D4AAFF` / `#FFD97D`) and increased contrast for sub-labels (`Formula: L + C`), position badges, and formulas across both `soul_matrix.html` and `script_board.html` for easy readability under live-stream camera lighting.
- [x] **8. Explicit Position Letter Header Prefixing (`Position X — Name`)**
  - Updated node headers across all reading views to explicitly prefix position letters (e.g., `Position A — Portrait / Avatar`, `Position L — Money Gateway Code`).
- [x] **9. Removal of Empty Section Heading Boxes**
  - Modified card rendering engine in both `soul_matrix.html` and `script_board.html` to omit empty section placeholder boxes when no text exists, keeping the reading board clean and clutter-free.
- [x] **10. Tab-Free Continuous Reading Flow**
  - Streamlined interpretation cards so all populated sections for any selected node display in a continuous scrollable reading flow without requiring repetitive tab clicking.
- [x] **11. Dedicated Matrix Programs Sidebar / Panel**
  - Extracted 3-node calculated combination programs (e.g. `15-20-5 The Rebel`) into a dedicated **Matrix Programs** panel, keeping individual chart nodes strictly separated.
- [x] **12. Flexible LIVE Database Prompt Format Support**
  - Configured LIVE database parser to dynamically support glanceable speaking prompt cards (3 Positive + 3 Shadow + 1 Summary) as Tracey tests them during TikTok LIVE readings.
- [x] **13. Official Nika Methodology Relationship & Money Channel Sync**
  - Synchronized all position letters, names, and formulas in the Relationship and Money Channels (`L: Money Gateway Code`, `R: Relationship Gateway Code`, `R1: Ideal Partner`, `M: Balance Point`, `O: Optimal Niche / Profession`) to align 1:1 with Nika Matrix Chapter 3.6.
- [x] **14. Personal Client PDF Report Generator (`to_be_red/` Reference Specs)**
  - Built 1-click **"⬇ Export PDF"** generator in `soul_matrix.html` that produces a styled, multi-page personal report:
    - Personalized warm greeting ("Dear [Client Name]!")
    - Chapter 1: SVG Matrix Diagram
    - Chapter 2: **Matrix Summary Diagram & Core Codes Table** (15 Coordinates Table: Points A, B, C, D, E, Karmic Tail, L, R, R1, M, O, 1st-4th Soul Purposes)
    - Chapter 3: 7-Chakra Health Matrix Table

---

## ✅ SECTION 3: Innovative Nika Methodology Features

- [x] **15. Interactive 7-Chakra Health Map Matrix (Chapter 4)**
  - Integrated 7-Chakra map (Sahasrara to Muladhara) with Physical, Energy, and Emotional levels directly in the derived panel and PDF report export.
- [x] **16. Purpose Timeline Breakdown (Chapter 3.8)**
  - Calculated 1st Purpose (Personal 20-40 yrs), 2nd Purpose (Social 40-60 yrs), 3rd Purpose (Spiritual 60+ yrs), and 4th Purpose (Planetary Mission).
- [x] **17. Ancestral Lineage & Parent-Child Karma Scanner**
  - Integrated automated calculations for Father's Male/Female lines (`F, G, F1, F2, G1, G2`) and Mother's Male/Female lines (`H, I, H1, H2, I1, I2`).

---

## 📋 Master Feature Summary Table (1 – 17)

| # | Item Name | Category | Status |
|---|-----------|----------|--------|
| **1** | **DOB Input Bar Relocation to Top** | ✅ Section 1 | [x] Completed |
| **2** | **Soul Potentials (U1, U2, U3)** | ✅ Section 1 | [x] Completed |
| **3** | **Dual Database Switcher (LIVE vs Deep Dive)** | ✅ Section 1 | [x] Completed |
| **4** | **Emotional Closeness (O, P, OP — Ch. 3.7)** | ✅ Section 1 | [x] Completed |
| **5** | **Interpretation Board Heading Simplification** | ✅ Section 1 | [x] Completed |
| **6** | **Automated Versioned Build & Release Script** | ✅ Section 1 | [x] Completed |
| **7** | **High-Contrast Formula & Label Text** | ✅ Section 2 | [x] Completed |
| **8** | **Explicit Position Headers (`Position X — Name`)** | ✅ Section 2 | [x] Completed |
| **9** | **Removal of Empty Section Heading Boxes** | ✅ Section 2 | [x] Completed |
| **10** | **Tab-Free Continuous Reading Flow** | ✅ Section 2 | [x] Completed |
| **11** | **Dedicated Matrix Programs Panel** | ✅ Section 2 | [x] Completed |
| **12** | **Flexible LIVE Database Prompt Format** | ✅ Section 2 | [x] Completed |
| **13** | **Relationship & Money Channel Nika Sync** | ✅ Section 2 | [x] Completed |
| **14** | **Personal PDF Report Generator (`to_be_red/`)** | ✅ Section 2 | [x] Completed |
| **15** | **Interactive 7-Chakra Health Map Matrix** | ✅ Section 3 | [x] Completed |
| **16** | **Purpose Timeline Breakdown** | ✅ Section 3 | [x] Completed |
| **17** | **Ancestral Lineage & Parent-Child Scanner** | ✅ Section 3 | [x] Completed |

---

## 🆕 NEW (Pending Separate Billing / Quotation)

> [!IMPORTANT]
> **ALL UNCONTRACTED NEW FEATURES ARE GATED BEHIND A FEATURE FLAG (`ENABLE_UNPAID_NEW_FEATURES = false`) IN CODE.**
> None of these items are active or delivered until client quote approval and payment are confirmed.

### Complete Un-Reduced NEW Feature Checklist

#### Category A: Soul Potentials & Compatibility Alignment
- [ ] **NEW-1A. Single Reading Soul Potentials Re-Keying** `<!-- Status: Pending Quotation & Payment -->`
  - Re-key Single Reading Soul Potentials ($A+B, C+D, U1+U2$) from $U1, U2, U3$ to dedicated keys (`SP1`, `SP2`, `SP3`) in `config.js`, `calc_engine.js`, `ui_controller.js`, and `pdf_exporter.js`.
- [ ] **NEW-1B. Compatibility Mode "Purpose of the Pair" Feature** `<!-- Status: Pending Quotation & Payment -->`
  - Wire $U1, U2, U3$ in Compatibility mode to represent "Purpose of the Pair" (connecting the 21/20/7 CSV interpretation rows to compatibility derived panel and side panel readings).

#### Category B: Channel Node Nomenclature & Formula Refactoring
- [ ] **NEW-2A. Node Letter & Title Migration (Point R → Point L)** `<!-- Status: Pending Quotation & Payment -->`
  - Rename `Point R` to `Point L` ("Central Balance Point — Money & Relationship Gateway") on the SVG Matrix chart, metadata config, side panel, and PDF exporter.
- [ ] **NEW-2B. Channel Calculation Formulas Adjustment** `<!-- Status: Pending Quotation & Payment -->`
  - Refactor formula logic in `calc_engine.js` so $L = K + J$, $N = K + L$, and $M = J + L$ per Nika's textbook specification.
- [ ] **NEW-2C. Database & CSV Position Key Migration** `<!-- Status: Pending Quotation & Payment -->`
  - Update position key lookups in `db_sync.js` and CSV parsers for migrated Relationship/Money Channel nodes.

#### Category C: SVG Matrix Geometry & Node Layout
- [ ] **NEW-3A. SVG Matrix Cross Geometry & Node Circle Drawing** `<!-- Status: Pending Quotation & Payment -->`
  - Add missing 3rd circular node SVG elements (`<g class="ng">`) to the top-left, top-right, and bottom-left arms of the diagonal/personal square cross in `soul_matrix.html`.
- [ ] **NEW-3B. Intermediate Cross Node Formula Integration** `<!-- Status: Pending Quotation & Payment -->`
  - Define calculation formulas and metadata for the 3 new intermediate cross nodes in `calc_engine.js` & `config.js` so they display live computed Arcanas on hover and click.

#### Category D: Compatibility Mode Display & Reporting
- [ ] **NEW-4A. Compatibility Mode Position Name Mapping & UI Switcher** `<!-- Status: Pending Quotation & Payment -->`
  - Create couple-specific position titles dictionary (e.g. Point E = "The Centre", Point B = "Union Core", Point M = "Meeting Place") and update `ui_controller.js` & `script_board.html` to switch position titles dynamically when in Compatibility mode.
- [ ] **NEW-4B. PDF Exporter Compatibility Report Label Integration** `<!-- Status: Pending Quotation & Payment -->`
  - Update `pdf_exporter.js` to render couple-specific position titles in Chapter 2 when generating Compatibility PDF reports.

---

### 2. Consolidated Client Quotation Summary (Tracey's Feedback)

- [ ] **NEW-1. Compatibility Mode "Purpose of the Pair" Feature** (Item 1B above) `<!-- Status: Pending Quotation & Payment -->`
- [ ] **NEW-2. Point R → Point L Channel Migration & Formula Refactoring** (Items 2A, 2B, 2C consolidated) `<!-- Status: Pending Quotation & Payment -->`
- [ ] **NEW-4A. Compatibility Mode Position Name Mapping & UI Switcher** (Item 4A above) `<!-- Status: Pending Quotation & Payment -->`
- [ ] **NEW-4B. PDF Exporter Compatibility Report Label Integration** (Item 4B above) `<!-- Status: Pending Quotation & Payment -->`

