# Conwy Catchment Pollution Audit — Phase 1 findings

*Independent portfolio project. Phase 1: real public data downloaded and a first
honest analysis. Nothing here is published. All numbers below come from the
downloaded files in `data/raw/`; no values were invented.*

## What was actually obtained

| Dataset | Source | What we got |
|---|---|---|
| NRW Water Quality Archive **station locations** | DataMapWales WFS `geonode:nrw_water_quality_archive_stations` | 1,306 stations in the search box; **347 in the Conwy WFD management catchment**, 340 open / 7 closed, **131 sampled at some point in 2015–2025** |
| NRW WFD Cycle 3 river classification, **2021 baseline** | DataMapWales WFS `geonode:nrw_wfd_river_waterbodies_c3_baseline_classification` | **23 Conwy river waterbodies** with overall/ecological/chemical status and element classes (phosphate, ammonia, dissolved oxygen, fish, invertebrates…) |
| NRW WFD Cycle 3 **2024 interim** classification (rivers + river catchments) | DataMapWales WFS `geonode:nrw_wfd_c3_2024_interim_rivers`, `..._river_catch` | Same **23 Conwy river waterbodies**, updated classes; catchment polygons used for the map and for assigning storm overflows |
| Storm-overflow EDM annual returns **2024** | The Rivers Trust ArcGIS compilation of WaSC returns to EA/NRW (Welsh data from Dŵr Cymru / Hafren Dyfrdwy) | 218 overflows in the search box; **34 inside Conwy river-catchment polygons** (33 with spill data) |

### What was NOT obtained (important)
- **Sample-level chemistry concentrations** (phosphate/ammonia in mg/l, 2015–2025).
  NRW publishes these only through a ShareFile download linked from the
  DataMapWales layer page. That download could not be retrieved in this phase,
  and the data.gov.uk / NRW metadata records point back to the same place —
  there is no alternative API/CSV endpoint. So Phase 1 uses **official WFD
  element status classes** (High/Good/Moderate/Poor/Bad) instead of raw
  concentrations. No per-station concentration statistics or trends are claimed.
- The UKCEH "Conwy catchment – spatial water chemistry" package (2007–2011)
  was downloaded but the zip contained only supporting documents, not the data
  table, so it was not used.
- The Environment Agency Water Quality API is England-focused and a test query
  near Conwy timed out; it was not used.

## Key findings

### 1. Overall river status is stuck, with a small slide at the bottom
Of the 23 Conwy river waterbodies:
- 2021 baseline: **10 Good, 12 Moderate, 1 Poor**
- 2024 interim: **10 Good, 11 Moderate, 2 Poor**

Matched waterbody-by-waterbody: 9 stayed Good, 1 dropped Good → Moderate,
1 improved Moderate → Good, 9 stayed Moderate, 2 dropped Moderate → Poor,
and the single 2021 Poor improved to Moderate. Net: same number at Good,
but more at Poor.

### 2. Phosphate is the weak physico-chemical element; ammonia and oxygen are not
2024 interim element classes (23 waterbodies):
- **Phosphate:** assessed in only 10 waterbodies — 2 High, 5 Good,
  **2 Moderate, 1 Poor** (3 of 10 assessed below Good); 13 not assessed/blank.
  Below-Good: **Nant Garreg-Ddu** (Moderate, and phosphate is its named
  driving element), **Hiraethlyn** (Moderate), **Nant y Fedw (Dulas)** (Poor).
- **Ammonia:** 20 High, 3 Good — **none below Good**.
- **Dissolved oxygen:** 17 High, 1 Good, 5 not assessed — none below Good.

In 2021 phosphate was assessed more widely (21 of 23: 10 High, 6 Good,
4 Moderate, 1 Poor). The drop in assessed waterbodies by 2024 (10 of 23)
means the two years are **not directly comparable** for phosphate — this is a
monitoring/classification-coverage change, not evidence of improvement.

### 3. Storm overflows: a small number of sites dominate
34 overflows fall inside Conwy catchment polygons; 33 have 2024 spill data.
Together they recorded **2,058 counted spills** and **27,700 hours** of spill
duration in 2024. Median 36 spills per overflow; mean 62.
Highest counted spills in 2024:
- Cwm Penmachno WwTW Settled Storm — **270 spills, 5,976 hrs** (Machno)
- Screened Storm Sewage at Dolwyddelan WwTW — **186 spills, 3,582 hrs** (Lledr)
- Capel Curig Sd. Scheme CSO — **175 spills, 2,841 hrs** (Llugwy)
- Dolgarrog CSO No. 2 — 148 spills; Cwm Penmachno CSO — 147; Rowen STW CSO — 130

Two of the three phosphate-below-Good waterbodies also contain frequent
spillers (Hiraethlyn: Eglwysbach WwTW, 88 spills; Nant y Fedw: two
Betws-yn-Rhos overflows, 72 + 54 spills). That is a **co-location worth
investigating, not proof of cause** — see limitations.

### 4. Monitoring footprint
347 NRW archive stations sit in the Conwy management catchment, but only
131 were sampled in 2015–2025, and many long records are sewage-treatment
effluent points (e.g. several STW final-effluent stations sampled every year
2000–2026). River-chemistry trend analysis in Phase 2 must separate effluent,
river, estuary and investigation points before averaging anything.

## Limitations (read before quoting any number)
- **No raw concentrations yet.** Element classes summarise multi-year data
  against site-specific standards (phosphate standards vary with alkalinity
  and altitude). They cannot be turned back into mg/l, and formal WFD
  classification is more complex than any single element.
- **EDM measures duration/frequency, not volume or pollutant load.** A long
  spill is not automatically a large phosphate load. Counted spills use the
  12/24-hour counting method. One overflow in the catchment set has no spill
  data (treated as missing, not zero).
- **Classification coverage changed** between 2021 and 2024 (especially
  phosphate), and element classes are "rolled forward" from different years
  (the `*_roll` fields) — they are not all 2024 measurements.
- NRW archive data are redacted for sensitive categories (groundwater,
  potable supply, third-party, investigation samples), and "deviating"
  results are flagged and should be excluded from statistics in Phase 2.
- Overflow-to-catchment assignment is point-in-polygon on outlet coordinates;
  a discharge near a boundary may affect the neighbouring waterbody.
- Anomalous orthophosphate results at Welsh freshwater points in 2014–2016
  are documented by NRW and affected the 2015 classification; relevant if
  Phase 2 extends trends back that far.

## Phase 2 next steps
1. Retrieve the NRW ShareFile chemistry files for the Conwy catchment
   (manual download in a browser is the reliable route), filter to river
   stations, exclude deviating results, and compute phosphate/ammonia/
   nitrate/DO/suspended-solids summaries and trends, 2015–2025.
2. Compare concentrations with indicative WFD good-status thresholds,
   labelled as indicative and site-dependent.
3. Join chemistry to the overflow and classification layers built here.
