# Conwy Catchment Pollution Audit — Phase 2 findings (sample-level chemistry)

*Independent portfolio project. Phase 2: real NRW Open Water Quality Archive
sample results, downloaded 26 Dec 2026 from NRW's ShareFile share (the only
route; see README). Nothing here is published. Every number below comes from
the downloaded files in `data/raw/sharefile/`; no values were invented.*

## What was obtained

- Two catchment files: `Conwy_2010_01_01_to_2019_12_31_...csv` (58,122 rows)
  and `Conwy_2020_01_01_to_2029_12_31_...csv` (51,693 rows), plus NRW's two
  index workbooks. Columns include station number/name, easting/northing,
  sampling datetime/reason/medium, parameter code/name, sample value, unit,
  sign qualifier (`<` = below detection limit), method and
  `deviating_result`.
- Filtered to **2015–2025**, the 131 target stations from Phase 1, and six
  determinands (exact names as in the data): **Orthophosphate, reactive as P**
  (0180, mg/l), **Ammoniacal Nitrogen as N** (0111, mg/l), **Nitrogen, Total
  Oxidised as N** (0116, mg/l — the archive has no nitrate-only determinand;
  TON = nitrate + nitrite), **Oxygen, Dissolved, % Saturation** (9901),
  **Oxygen, Dissolved as O2** (9924, mg/l), **Solids, Suspended at 105 C**
  (0135, mg/l).
- 8,294 rows matched; **143 deviating results excluded** per NRW guidance,
  leaving **8,151 clean results at 120 stations** (85 river/other).
  Counts: orthophosphate 1,097 (53 stations), ammoniacal N 1,789 (69),
  TON 1,172 (53), DO %sat 1,979 (95), DO mg/l 46 (6, 2015 only),
  suspended solids 2,068 (54).
- Below-detection-limit handling: `<` values enter statistics at **half the
  stated limit**, flagged per row (`censored_below_dl`). Censored shares are
  high for orthophosphate (481/1,097, 44%), suspended solids (785/2,068,
  38%) and ammoniacal N (541/1,789, 30%) — medians near the detection limit
  must be read with that in mind.

## Key findings

### 1. Main-stem Conwy phosphate is low; two tributaries carry the problem
This matches Phase 1's classification result with real concentrations:
- R. Conwy at Railway Bridge (S25001): median orthophosphate **0.010 mg/l**
  (n=49, 2016–2025). Gower Bridge (S25364): **0.012 mg/l** (n=31).
  Upstream at R. Conwy u/s Merddwr conf. (S25016): **0.009 mg/l** (n=23).
  So along the main stem, upstream-to-downstream, medians stay around
  0.01 mg/l — well below an indicative ~0.05 mg/l good-status level
  (site-specific standards vary; indicative only).
- **Nant Garreg Ddu (S26285)** — phosphate Moderate in Phase 1: median
  **0.042 mg/l** (n=23), annual medians 0.026–0.104 mg/l, i.e. around/above
  the indicative level in most years.
- **Nant y Fedw u/s Afon Dulas (S28204)** — phosphate Poor in Phase 1:
  median **0.109 mg/l** (n=60, 2019–2025), annual medians 0.062–0.288 mg/l,
  above the indicative level every year. The highest river-station median
  (n≥8) is Nant y Fedw u/s Peniarth Farm (S28202), **0.166 mg/l** (n=13),
  followed by other Dulas-system and coastal-stream points
  (Nant ysgubornewydd 0.091, Nant y Groes 0.084–0.086 mg/l).
- Effluent points are a different world, as expected: the 3 effluent
  stations with orthophosphate data have medians of ~1.0–3.0 mg/l. They are
  kept separate from all river statistics here.

### 2. Ammonia and dissolved oxygen confirm Phase 1: not the problem
River stations, all years pooled: ammoniacal N median **0.015 mg/l**
(indicative good-status level ~0.3 mg/l), DO median **98.1% saturation**
(annual medians 96.3–102.3%). TON median 0.45 mg/l. Suspended-solids
median 1.5 mg/l, which is half the common 3 mg/l detection limit — i.e.
most river samples are below detection; this determinand says little at
these concentrations with this method.

### 3. "Trends" are dominated by changing monitoring effort — read carefully
Annual river-station medians jump around (orthophosphate: 0.046 mg/l in
2019, 0.002 in 2023–24, 0.025 in 2025) mainly because **which stations were
sampled changed**: only 6–10 river stations contribute chemistry in
2016–2021, versus 23–33 in 2023–2025, and the newer programme includes
more lowland/coastal streams. The 2023–24 orthophosphate median of
0.002 mg/l is half the 0.004 mg/l detection limit — over 60% of those
samples were below detection. These pooled annual medians are **not**
evidence that the catchment got cleaner then dirtier. Station-level series
(chart 6) are the honest trend view: main-stem stations flat and low,
Nant y Fedw persistently high, Nant Garreg Ddu variable around the
indicative level.

### 4. The 2014–16 orthophosphate anomaly
NRW documented anomalous orthophosphate results at Welsh freshwater points
in 2014–2016. In this extract, river orthophosphate sampling in 2015 is
minimal (7 samples, 1 station) and 2016 medians sit on a higher detection
limit (0.02 mg/l vs 0.004 mg/l from ~2020). Early years are therefore not
comparable with later ones at low concentrations; no conclusion is drawn
from 2015–16 phosphate values here.

## Limitations
- Half-detection-limit substitution is a convention, not a measurement;
  with 44% of orthophosphate results censored, low medians are approximate.
- Station type (river/effluent/lake) is a name-based guess from Phase 1;
  the chemistry file's own `sampling_medium` should be cross-checked before
  any station is quoted individually.
- Indicative thresholds only: formal WFD phosphate standards are
  site-specific (alkalinity/altitude) and classification uses multi-year
  statistics. Nothing here reclassifies a waterbody.
- Spot samples, uneven frequency, changing station mix; no flow data joined
  yet, so no loads — concentrations only.
- NRW archive redactions (groundwater, potable, third-party, investigation)
  still apply; deviating results excluded (143 rows).

## Outputs
- `data/clean/conwy_chemistry_2015_2025_clean.csv` (8,151 rows),
  `conwy_chemistry_station_summary_2015_2025.csv`,
  `conwy_chemistry_annual_river_medians.csv`,
  `conwy_chemistry_key_stations_annual.csv`
- `outputs/chart5`–`chart9` PNGs, `outputs/phase2_summary.json`
- Reproduce: `python3 analysis/phase2_analysis.py`
