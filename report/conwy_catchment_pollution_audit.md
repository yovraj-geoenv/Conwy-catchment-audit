# Conwy Catchment Pollution Audit

## Phosphate, water quality and storm overflows in the River Conwy catchment, North Wales

**Author:** Yovraj
MBA Environmental Management, Bangor University · BSc Geology · Graduate Member of ISEP (Grad ISEP)
Conservation & Catchment Field Volunteer, North Wales Wildlife Trust

**Date:** December 2026
**Status:** Independent portfolio project, based only on public open data

---

## Executive summary

I carried out this audit to answer a practical question: where in the River Conwy catchment is pollution actually holding rivers back, and where is the evidence weaker than it first looks? I used only public data — Natural Resources Wales (NRW) water quality monitoring and Water Framework Directive (WFD) classifications, and 2024 storm-overflow Event Duration Monitoring (EDM) returns compiled by The Rivers Trust.

The main findings are:

1. **Overall river status is stuck.** Of the 23 Conwy river waterbodies, 10 were at Good overall status in both the 2021 baseline and the 2024 interim classification. The number at Poor rose from one to two over the same period.
2. **Phosphate is the weak physico-chemical element; ammonia and dissolved oxygen are not.** In 2024, ammonia was High or Good in all 23 waterbodies and dissolved oxygen was High or Good in all 18 assessed. Phosphate was below Good in three of the ten waterbodies where it was assessed: Nant Garreg-Ddu (Moderate), Hiraethlyn (Moderate) and Nant y Fedw, in the Dulas system (Poor).
3. **The main stem of the Conwy has low phosphate. Two tributaries carry the problem.** Across 2015–2025, median orthophosphate on the main Conwy was 0.009–0.012 mg/l, well below an indicative good-status level of about 0.05 mg/l. By contrast, Nant Garreg Ddu had a median of 0.042 mg/l and Nant y Fedw upstream of the Afon Dulas had a median of 0.109 mg/l — above the indicative level in every year sampled. The highest river-station median was 0.166 mg/l on Nant y Fedw upstream of Peniarth Farm.
4. **Storm overflows spilled often in 2024, and a small number of sites dominate.** The 33 overflows with data inside the catchment recorded 2,058 counted spills totalling about 27,700 hours. The median overflow spilled 36 times. The worst site, Cwm Penmachno Wastewater Treatment Works Settled Storm, spilled 270 times for 5,976 hours.
5. **Co-location is not causation.** Two of the three phosphate-below-Good waterbodies also contain frequently spilling overflows. That is a reason to investigate those sub-catchments first, not proof that the overflows caused the phosphate results. EDM records how long and how often an overflow discharged; it does not record volume or pollutant load.

This is an independent portfolio project. It is not commissioned work, it does not reclassify any waterbody, and it should not be quoted as an official assessment. Its value is in bringing three public datasets together, showing the working, and being clear about what the data can and cannot support.

---

## 1. Introduction and aims

I have a background in geology and environmental management, I volunteer on catchment and conservation fieldwork in North Wales, and I currently work on live infrastructure sites where drainage, silt control and pollution prevention are part of the day job. I wanted a project that joined those things up and tested whether I could take a real catchment question from raw public data through to a defensible set of findings.

The River Conwy was the obvious choice. It is local, I know parts of it from volunteering, and it has a useful mix of pressures: upland headwaters in Eryri, farmed lowland tributaries, several small towns, wastewater treatment works, and a long-standing public debate about sewage spills. It also has good public data, which matters — a project like this stands or falls on whether someone else can check it.

The aims were:

- to establish, from official classification data, which elements are preventing Conwy river waterbodies from reaching Good status;
- to test that picture against sample-level chemistry from 2015 to 2025, station by station;
- to rank storm overflows in the catchment by spill frequency and duration in 2024;
- to identify where the different datasets point at the same places, and where they do not;
- to state the limitations plainly, so that no number in this report is stronger than the data behind it.

## 2. Study area

The study area is the Conwy WFD management catchment in North Wales, as defined in NRW's classification layers. It covers the River Conwy from its upland headwaters through Betws-y-Coed, Llanrwst and Conwy to the estuary, together with tributaries including the Llugwy, Lledr, Machno, Dulyn, Roe, Gyffin and Hiraethlyn, and the separate Dulas system to the east, which includes Nant y Fedw. In total the catchment contains 23 classified river waterbodies.

NRW's Water Quality Archive lists 347 sampling stations in this management catchment, of which 340 are open and 131 were sampled at some point between 2015 and 2025. Many of the longest-running stations are sewage treatment works final-effluent points rather than river points, so station type has to be separated before any averaging is done. Figure 1 shows the station network and the storm overflows used in this audit.

![Figure 1 — NRW sampling stations and 2024 storm overflows in the Conwy catchment](../outputs/map_conwy_stations_overflows.png)

*Figure 1. NRW Water Quality Archive stations and storm overflows assigned to Conwy river-catchment polygons. Overflow assignment is point-in-polygon on outlet coordinates; a discharge near a boundary may affect the neighbouring waterbody.*

The catchment is not uniform, and that matters for interpretation. The upland tributaries — the Llugwy, Lledr and Machno — drain steep, wet, low-productivity land and would be expected to have naturally low phosphate. The lowland and coastal streams in the east, including the Dulas system and Nant y Fedw, drain more intensively farmed land and pass more settlements. A single catchment average would hide exactly the contrast this audit is looking for, so results are reported by waterbody and by station wherever possible.

## 3. Data sources and methods

### 3.1 Data sources

Four public datasets were used, all downloaded on 26 December 2026 and kept unchanged in `data/raw/`.

**NRW Open Water Quality Archive — station locations.** Downloaded from DataMapWales as a Web Feature Service (WFS) layer. This gave 1,306 stations in the search box around the catchment, of which 347 fall in the Conwy management catchment.

**NRW Open Water Quality Archive — sample results.** Sample-level chemistry is not available through the WFS service. NRW publishes it as catchment files through a ShareFile download linked from the DataMapWales layer page; that is the only route, as the data.gov.uk and NRW metadata records point back to the same page. I downloaded the two Conwy files covering 2010–2019 (58,122 rows) and 2020–2029 (51,693 rows), plus NRW's two index workbooks. Each row records the station, sampling date and time, sampling reason and medium, parameter code and name, value, unit, a sign qualifier (`<` meaning below the detection limit), method, and a `deviating_result` flag.

**NRW WFD Cycle 3 classifications.** The 2021 baseline river classification and the 2024 interim classification (rivers and river catchments), downloaded from DataMapWales WFS layers. Both cover the same 23 Conwy river waterbodies, with overall, ecological and chemical status and element classes for phosphate, ammonia, dissolved oxygen, fish, invertebrates and others. The 2024 catchment polygons were also used for mapping and for assigning storm overflows.

**Storm-overflow EDM annual returns, 2024.** The Rivers Trust compilation of water company returns to the Environment Agency and NRW; the Welsh returns come from Dŵr Cymru Welsh Water and Hafren Dyfrdwy. I queried the published ArcGIS service for the area around the catchment, which returned 218 overflows, then assigned overflows to Conwy waterbody-catchment polygons by point-in-polygon on outlet eastings and northings. That left 34 overflows inside the catchment, 33 of them with 2024 spill data.

NRW data are © Natural Resources Wales, reused under the Open Government Licence, and contain Ordnance Survey data. The EDM compilation is © The Rivers Trust and the water companies, as stated by the publisher. Full URLs are in the references.

Two other sources were checked and not used. A UKCEH Conwy spatial water chemistry package (2007–2011) contained only supporting documents, not the data table. The Environment Agency Water Quality API is an England archive and does not hold NRW Wales samples.

### 3.2 Chemistry filtering and cleaning

The chemistry extract was filtered to 2015–2025, to the 131 stations sampled in that period, and to six determinands, using the exact names in the archive:

- Orthophosphate, reactive as P (parameter 0180, mg/l)
- Ammoniacal Nitrogen as N (0111, mg/l)
- Nitrogen, Total Oxidised as N (0116, mg/l) — the archive has no nitrate-only determinand; total oxidised nitrogen is nitrate plus nitrite
- Oxygen, Dissolved, % Saturation (9901)
- Oxygen, Dissolved as O2 (9924, mg/l)
- Solids, Suspended at 105 °C (0135, mg/l)

That gave 8,294 matched rows. Following NRW guidance, 143 results flagged as deviating were excluded, leaving **8,151 clean results at 120 stations**, 85 of them river stations. Counts by determinand were: orthophosphate 1,097 results at 53 stations; ammoniacal nitrogen 1,789 at 69; total oxidised nitrogen 1,172 at 53; dissolved oxygen % saturation 1,979 at 95; dissolved oxygen mg/l 46 at 6 stations (2015 only); suspended solids 2,068 at 54.

Results reported as below the detection limit (`<`) were included in statistics at **half the stated limit**, and flagged row by row in the cleaned data. This is a common convention, not a measurement, and it matters here because censoring is heavy: 44% of orthophosphate results (481 of 1,097), 38% of suspended solids (785 of 2,068) and 30% of ammoniacal nitrogen (541 of 1,789) were below detection. Medians close to the detection limit should be read as approximate.

River, effluent and lake stations were kept separate throughout. Effluent points are expected to have far higher concentrations than rivers — the three effluent stations with orthophosphate data had medians of roughly 1.0–3.0 mg/l — and including them in river statistics would distort every result. Station type was assigned from station names in the first phase of the project; this is a name-based classification and should be cross-checked against the archive's own `sampling_medium` field before any individual station is quoted elsewhere.

### 3.3 Classification comparison

The 2021 baseline and 2024 interim classifications were matched waterbody by waterbody for the 23 Conwy river waterbodies. Overall status and the phosphate, ammonia and dissolved oxygen element classes were compared. A blank element class was treated as "not assessed in that layer", not as a pass or a fail. Element classes are rolled forward from different years — the layers record this in roll-forward fields — so they are not all measurements from the classification year.

### 3.4 Storm-overflow ranking

Overflows inside Conwy catchment polygons were ranked by 2024 counted spills (the 12/24-hour counting method) and by total spill duration in hours. One overflow in the catchment set has no spill data and was treated as missing, not zero. EDM records frequency and duration only. It does not record discharge volume, and it does not record pollutant load, so it is never used in this report as a load estimate.

### 3.5 Thresholds

Where concentrations are compared with a good-status level, the level is **indicative only** — about 0.05 mg/l for orthophosphate and about 0.3 mg/l for ammoniacal nitrogen. Formal WFD phosphate standards are site-specific and vary with alkalinity and altitude, and classification uses multi-year statistics, not single medians. Nothing in this report reclassifies a waterbody.

## 4. Results

### 4.1 Overall river status, 2021 to 2024

Of the 23 Conwy river waterbodies, overall status in the 2021 baseline was 10 Good, 12 Moderate and 1 Poor. In the 2024 interim classification it was 10 Good, 11 Moderate and 2 Poor (Figure 2). The headline — the same number at Good — hides movement underneath. Matched waterbody by waterbody: nine stayed Good, one dropped from Good to Moderate, one improved from Moderate to Good, nine stayed Moderate, two dropped from Moderate to Poor, and the single 2021 Poor waterbody improved to Moderate.

So the fair summary is not that the catchment is improving or deteriorating overall. It is stuck, with a small slide at the bottom: as many waterbodies at Good as before, and more at Poor.

![Figure 2 — Overall WFD status of 23 Conwy river waterbodies, 2021 baseline vs 2024 interim](../outputs/chart1_wfd_overall_2021_vs_2024.png)

*Figure 2. Overall status, 2021 baseline and 2024 interim classification, 23 Conwy river waterbodies.*

### 4.2 Which elements are holding waterbodies back?

The 2024 interim element classes separate the problem clearly (Figure 3):

- **Ammonia:** 20 High, 3 Good — none below Good.
- **Dissolved oxygen:** 17 High, 1 Good, 5 not assessed — none below Good.
- **Phosphate:** assessed in only 10 of the 23 waterbodies — 2 High, 5 Good, 2 Moderate and 1 Poor. Three of the ten assessed were below Good: **Nant Garreg-Ddu** (Moderate, with phosphate named as its driving element), **Hiraethlyn** (Moderate) and **Nant y Fedw (Dulas)** (Poor). Thirteen waterbodies were not assessed for phosphate in 2024.

That last point needs care. In 2021 phosphate was assessed in 21 of 23 waterbodies (10 High, 6 Good, 4 Moderate, 1 Poor). By 2024 it was assessed in only 10. The two years are therefore not directly comparable for phosphate. Fewer below-Good results in 2024 is a change in monitoring and classification coverage, not evidence that phosphate improved. Any report that presented it as improvement would be misleading.

![Figure 3 — Phosphate, ammonia and dissolved oxygen element classes, 2024 interim](../outputs/chart2_element_status_2024.png)

*Figure 3. Element classes in the 2024 interim classification. Phosphate was assessed in only 10 of 23 waterbodies; ammonia in all 23 and dissolved oxygen in 18.*

### 4.3 Chemistry, 2015–2025: a clean main stem and two problem tributaries

The sample-level chemistry supports the classification picture, and adds the concentrations behind it.

**Main-stem Conwy.** Median orthophosphate along the main river was low and flat from upstream to downstream: 0.009 mg/l upstream of the Merddwr confluence (station S25016, n=23), 0.010 mg/l at Railway Bridge (S25001, n=49, 2016–2025) and 0.012 mg/l at Gower Bridge (S25364, n=31). All three are well below the indicative good-status level of about 0.05 mg/l. On this evidence, phosphate in the main Conwy is not the problem.

**Nant Garreg Ddu.** The station on this tributary (S26285), classified Moderate for phosphate, had a median orthophosphate of 0.042 mg/l (n=23), with annual medians ranging from 0.026 to 0.104 mg/l. That is around or above the indicative level in most years — consistent with a waterbody sitting just the wrong side of Good, and variable enough that individual years move either way.

**Nant y Fedw.** This is the clearest problem in the catchment. Nant y Fedw upstream of the Afon Dulas (S28204), in the waterbody classified Poor for phosphate, had a median of 0.109 mg/l (n=60, 2019–2025), with annual medians from 0.062 to 0.288 mg/l — above the indicative level in every year. The highest river-station median in the catchment (for stations with at least eight samples) was also on this stream: Nant y Fedw upstream of Peniarth Farm (S28202) at 0.166 mg/l (n=13). Other elevated medians were in the same eastern, lowland part of the catchment: Nant Ysgubornewydd at 0.091 mg/l, Nant y Groes at 0.084–0.086 mg/l, and points on the River Dulas itself at 0.074–0.078 mg/l (Figure 4).

The pattern is consistent: upland and main-stem sites are low; a group of lowland tributaries in the Dulas system and nearby coastal streams is elevated, with Nant y Fedw the worst of them.

![Figure 4 — Median orthophosphate by river station, 2015–2025](../outputs/chart7_station_phosphate_medians.png)

*Figure 4. Median orthophosphate (reactive as P) by river station, 2015–2025. Below-detection results included at half the detection limit. The indicative good-status level of about 0.05 mg/l is site-dependent and shown for scale only.*

Station-level annual medians for the four longest-record stations are shown in Figure 5. The two main-stem Conwy stations stay low throughout. Nant y Fedw stays high throughout. Nant Garreg Ddu moves around the indicative level. There is no obvious step change in any of the four series, but sample numbers per year are small, so only large changes would be visible.

![Figure 5 — Annual median orthophosphate at four key stations](../outputs/chart6_key_stations_phosphate.png)

*Figure 5. Annual median orthophosphate at two main-stem Conwy stations and the two problem tributaries. Early years have small sample numbers and a higher detection limit; see Section 5.*

### 4.4 Ammonia, oxygen, nitrogen and suspended solids

Across all river stations and years pooled, median ammoniacal nitrogen was 0.015 mg/l, against an indicative good-status level of about 0.3 mg/l. Median dissolved oxygen was 98.1% saturation, with annual medians between 96.3% and 102.3%. Median total oxidised nitrogen was 0.45 mg/l. These results confirm the classification: ammonia and oxygen are not the pressures holding Conwy waterbodies back.

Suspended solids are harder to read. The river median was 1.5 mg/l, which is exactly half the common 3 mg/l detection limit — in other words, most river samples were below detection. With this method, at these concentrations, the determinand says little. That is a finding in itself: routine spot sampling with a 3 mg/l detection limit will not characterise sediment pressures in a catchment like this, and anyone needing sediment evidence would need event-based sampling or turbidity monitoring instead.

### 4.5 Why pooled annual medians should not be read as trends

Annual river-station medians for orthophosphate jump around — 0.046 mg/l in 2019, 0.002 mg/l in 2023 and 2024, 0.025 mg/l in 2025 (Figure 6). It would be easy, and wrong, to present that as the catchment getting cleaner and then dirtier.

The jumps are mainly an artefact of which stations were sampled. Only 6–10 river stations contributed chemistry in each year from 2016 to 2021, against 23–33 per year in 2023–2025, and the newer programme includes more lowland and coastal streams. The 2023–24 median of 0.002 mg/l is half the 0.004 mg/l detection limit, because over 60% of those samples were below detection. Sample counts by year are shown in Figure 7.

The honest trend view is the station-level one in Figure 5: main-stem stations flat and low, Nant y Fedw persistently high, Nant Garreg Ddu variable around the indicative level. I have deliberately not fitted catchment-wide trend lines to data whose station mix changed this much.

![Figure 6 — Pooled annual river medians, orthophosphate and ammoniacal nitrogen](../outputs/chart5_annual_medians_phosphate_ammonia.png)

*Figure 6. Pooled annual river-station medians. These are not trends: the station mix changed substantially over the period.*

![Figure 7 — Chemistry samples per year](../outputs/chart8_samples_per_year.png)

*Figure 7. Number of clean chemistry results per year in the extract, showing the step up in monitoring effort from 2022 onwards.*

![Figure 8 — Pooled annual river medians, dissolved oxygen and suspended solids](../outputs/chart9_annual_medians_do_ss.png)

*Figure 8. Dissolved oxygen stays close to saturation throughout. The suspended-solids median sits on half the detection limit in most years.*

### 4.6 Storm overflows in 2024

Thirty-four storm overflows fall inside Conwy catchment polygons; 33 have 2024 spill data. Together they recorded **2,058 counted spills** and about **27,700 hours** of spill duration in 2024. The median overflow spilled 36 times; the mean was 62, which shows how strongly a small number of sites dominate the total (Figures 9 and 10).

The highest counted spills in 2024 were:

| Overflow | Waterbody catchment | Counted spills | Duration (hours) |
|---|---|---:|---:|
| Cwm Penmachno WwTW Settled Storm | Machno | 270 | 5,976 |
| Screened Storm Sewage at Dolwyddelan WwTW | Lledr | 186 | 3,582 |
| Capel Curig Sd. Scheme CSO | Llugwy | 175 | 2,841 |
| Dolgarrog CSO No. 2 | Dulyn | 148 | 2,142 |
| Cwm Penmachno CSO | Machno | 147 | 2,525 |
| CSO at Rowen STW | Roe | 130 | 415 |

Two sites in the same small village, Cwm Penmachno, account for 417 counted spills between them. Three of the top six are in the upland Llugwy, Lledr and Machno sub-catchments — the same part of the catchment where river phosphate is low. Frequent spilling and elevated river phosphate are not, in this catchment, simply the same map.

There are two places where they do coincide. Two of the three phosphate-below-Good waterbodies contain frequently spilling overflows: Hiraethlyn contains Eglwysbach Wastewater Treatment Works (88 spills, 1,406 hours in 2024), and Nant y Fedw contains two Betws-yn-Rhos overflows (72 spills / 1,437 hours and 54 spills / 811 hours). Section 5 discusses what that does and does not mean.

![Figure 9 — Highest-spilling storm overflows in the Conwy catchment, 2024](../outputs/chart3_top_storm_overflows_2024.png)

*Figure 9. Counted spills in 2024 for the highest-spilling overflows inside Conwy catchment polygons. Counted spills use the 12/24-hour method.*

![Figure 10 — Distribution of 2024 counted spills across catchment overflows](../outputs/chart4_spill_distribution_2024.png)

*Figure 10. Most overflows spilled relatively few times in 2024; a small number spilled very often. Median 36 counted spills.*

## 5. Discussion

### 5.1 A source–pathway–receptor reading

Read together, the three datasets describe two different problems in two different parts of the catchment, and it is important not to merge them into one story.

**In the east, the receptor is showing phosphate pressure.** Nant y Fedw and, to a lesser extent, Nant Garreg Ddu and other Dulas-system and coastal streams have phosphate concentrations that are persistently above indicative good-status levels, and the classification agrees: Poor and Moderate respectively. The sources in lowland farmed catchments are usually a mixture — treated sewage effluent, storm overflows, septic tanks, farmyard and field runoff, and legacy phosphorus in soils and sediments. The pathways are both point (a pipe) and diffuse (rainfall washing material off land). This audit can show where the receptor is failing and which potential point sources sit in the same sub-catchment. It cannot apportion the load between sources, because that needs flow data, effluent quality data and diffuse-source evidence that are not in these datasets.

**In the uplands, the source pressure is visible but the receptor chemistry is not failing on phosphate.** The most frequent storm overflows in 2024 were on the Machno, Lledr and Llugwy, where river phosphate medians are low. That does not make those spills harmless — storm sewage carries bacteria, ammonia, solids and litter as well as phosphate, and short-duration events are exactly what monthly spot sampling is worst at catching. It does mean that a phosphate-led argument will not, on its own, make the case about upland overflows. The case there rests on spill frequency and duration, on bathing and recreational water quality downstream, and on what event sampling would show — none of which this audit measures directly.

### 5.2 Co-location is not causation

Hiraethlyn and Nant y Fedw each contain frequently spilling overflows and each is below Good for phosphate. That co-location is worth investigating first, because it is where two independent datasets point at the same sub-catchments. It is not proof that the overflows caused the phosphate results, for three reasons.

First, EDM records duration and frequency, not volume or load. A long spill of dilute storm sewage may carry less phosphate than a short spill of stronger sewage, and neither can be converted into a load from EDM data alone. Second, treated effluent discharges continuously, while storm overflows discharge intermittently; in many catchments the continuous treated discharge is the larger phosphate source even where overflows spill often. The effluent stations in this extract had orthophosphate medians of roughly 1.0–3.0 mg/l, two orders of magnitude above the main-stem river, which underlines how much the answer depends on effluent flow and quality. Third, diffuse agricultural sources are present in exactly the lowland sub-catchments where phosphate is elevated, and they are invisible in both the EDM and classification datasets.

The correct conclusion is a prioritised question, not an answer: in Nant y Fedw and Hiraethlyn, how much of the phosphate load comes from treated effluent, how much from storm overflows, and how much from diffuse sources? That is answerable, but it needs flow-gauged sampling upstream and downstream of the discharges, effluent flow and quality data, and a walkover survey of farm and septic-tank sources.

### 5.3 What the monitoring itself is telling us

Three features of the monitoring deserve as much attention as the results.

First, phosphate classification coverage fell from 21 of 23 waterbodies in 2021 to 10 of 23 in 2024. Whatever the operational reason, it means the headline classification comparison cannot show phosphate change, and 13 waterbodies currently have no phosphate element class in the interim layer. Second, chemistry effort stepped up sharply from 2022 onwards, from 6–10 river stations a year to 23–33, with more lowland streams included. That is welcome — it is why the Dulas-system problem is now visible in concentrations as well as classes — but it breaks simple trend comparisons. Third, detection limits and censoring limit what can be said at low concentrations: 44% of orthophosphate results were below detection, the detection limit itself changed over the period (0.02 mg/l in 2016 against 0.004 mg/l from around 2020), and NRW has documented anomalous orthophosphate results at Welsh freshwater points in 2014–2016. In this extract, river orthophosphate sampling in 2015 amounted to seven samples at one station. I have drawn no conclusions from 2015–16 phosphate values.

None of this makes the data unusable. It means the defensible products are station-level summaries over the full period, classification comparisons that acknowledge coverage change, and rankings within a single year — which is what this report presents.

## 6. Limitations

- **Censoring.** 44% of orthophosphate, 38% of suspended-solids and 30% of ammoniacal nitrogen results were below the detection limit and entered statistics at half the limit. Low medians are therefore approximate. A more formal treatment would use censored-data methods; the half-limit convention was chosen for transparency and is flagged in the cleaned data.
- **Changing station mix and effort.** Which stations were sampled changed substantially between 2015 and 2025. Pooled annual medians are not trends, and no catchment-wide trend is claimed.
- **Detection-limit change and the 2014–16 anomaly.** Early phosphate values are not comparable with later ones at low concentrations.
- **Indicative thresholds.** The ~0.05 mg/l phosphate and ~0.3 mg/l ammonia levels used for scale are indicative. Formal WFD standards are site-specific, and classification uses multi-year statistics. Nothing here reclassifies a waterbody.
- **EDM is duration, not load.** Spill counts and hours cannot be converted into volumes or phosphate loads. One catchment overflow had no 2024 spill data and was treated as missing.
- **No flow data.** Concentrations only; no loads were calculated. Joining National River Flow Archive data would be the next step for load estimation at gauged sites.
- **Spot samples.** Routine samples are unevenly spaced and will miss short pollution events, including most storm-overflow discharges.
- **Station type.** River/effluent/lake assignment is name-based and should be cross-checked against the archive's sampling-medium field before individual stations are quoted elsewhere.
- **Archive redactions.** NRW redacts sensitive categories (groundwater, potable supply, third-party and investigation samples) from the open archive. Deviating results (143 rows) were excluded.
- **Boundary assignment.** Overflows were assigned to catchment polygons by outlet coordinates; a discharge near a boundary may affect the neighbouring waterbody.
- **Classification roll-forward.** Element classes are rolled forward from different years and are not all measurements from the classification year.

## 7. Recommendations

These are recommendations for further investigation, in the order I would do them. They are not findings.

1. **Start with Nant y Fedw.** It has the worst phosphate classification, the highest river-station medians, and two frequently spilling overflows in the same sub-catchment. A source-apportionment study there — flow-gauged sampling upstream and downstream of the Betws-yn-Rhos discharges, effluent flow and quality data, and a farm/septic-tank walkover — would answer the question this audit can only raise.
2. **Do the same, at smaller scale, for Hiraethlyn and Nant Garreg Ddu.** Both sit close to the Good/Moderate boundary for phosphate, where a modest load reduction could change the class. Nant Garreg Ddu's variability (annual medians 0.026–0.104 mg/l) suggests an intermittent or seasonal source worth pinning down.
3. **Treat the upland overflow problem on its own terms.** Cwm Penmachno, Dolwyddelan and Capel Curig spilled 270, 186 and 175 times in 2024. The evidence needed there is event-based: downstream bacterial and ammonia sampling during spills, and scrutiny of why these assets spill so often in a high-rainfall catchment — infiltration, capacity, or both.
4. **Join flow data before talking about loads.** Adding National River Flow Archive daily flow at gauged Conwy sites would allow load estimates and flow-weighted concentrations, and would separate chronic pollution from wet-weather effects.
5. **Keep the newer lowland monitoring going.** The post-2022 expansion into lowland and coastal streams is what made the Dulas-system phosphate problem visible in concentrations. Losing those stations would lose the ability to tell whether anything improves.
6. **Report classification coverage alongside classification.** Any future comparison of Conwy status should state how many waterbodies were assessed for each element, so that coverage change is never mistaken for environmental change.

## 8. Conclusion

The Conwy catchment does not have a general phosphate problem. It has a specific one, in a group of lowland tributaries in the east, with Nant y Fedw the clearest case: classified Poor for phosphate, median 0.109 mg/l, above the indicative good-status level every year sampled, while the main river runs at about 0.01 mg/l. Ammonia and dissolved oxygen are not holding waterbodies back. Separately, storm overflows spilled 2,058 times in 2024, concentrated at a small number of sites, mostly in the uplands where river phosphate is low. Where the two problems overlap — Nant y Fedw and Hiraethlyn — is where investigation should start, with the discipline to remember that co-location is a question, not a conclusion.

For me, the project also did what I wanted it to do professionally. It took a catchment I know from field volunteering, worked from raw public data through cleaning decisions I had to justify — deviating results, detection limits, station types, coverage change — and produced findings I can defend line by line. The next version will add flow data and, I hope, some field verification of my own on Nant y Fedw.

## References

- Natural Resources Wales, Water Quality Archive station locations, DataMapWales layer page: https://datamap.gov.wales/layers/geonode:nrw_water_quality_archive_stations
- Natural Resources Wales, Open Water Quality Archive sample results (Conwy catchment files, 2010–2019 and 2020–2029), via the ShareFile download linked from the DataMapWales layer page above.
- Natural Resources Wales, WFD Cycle 3 river classification, 2021 baseline (DataMapWales WFS layer `geonode:nrw_wfd_river_waterbodies_c3_baseline_classification`).
- Natural Resources Wales, WFD Cycle 3 2024 interim classification, rivers and river catchments: https://datamap.gov.wales/layergroups/geonode:nrw_wfd_c3_2024_interim
- The Rivers Trust, Storm Overflow EDM Annual Returns 2024 (compilation of water company returns; Welsh data from Dŵr Cymru Welsh Water and Hafren Dyfrdwy): https://services3.arcgis.com/Bb8lfThdhugyc4G3/arcgis/rest/services/Storm_Overflow_EDM_Annual_Returns_2024/FeatureServer/0

All datasets were downloaded on 26 December 2026. NRW data © Natural Resources Wales, reused under the Open Government Licence; contains Ordnance Survey data (licence AC0000849444). EDM compilation © The Rivers Trust / water companies as stated by the publisher.

## Appendix A. Data files and reproducibility

All files are in the project folder, `conwy-catchment-audit/`.

**Raw data (`data/raw/`)** — downloaded files kept exactly as retrieved: NRW station, WFD 2021 baseline and WFD 2024 interim GeoJSON; EDM 2024 GeoJSON; and in `data/raw/sharefile/`, the two NRW Conwy chemistry CSVs and NRW's two index workbooks.

**Cleaned data (`data/clean/`)**

| File | Contents |
|---|---|
| `conwy_stations.csv` | 347 NRW archive stations in the Conwy management catchment |
| `conwy_phase2_target_stations.csv` | 131 stations sampled in 2015–2025, with station-type assignment |
| `conwy_wfd_rivers_2021_baseline.csv` | 23 river waterbodies, 2021 baseline classes |
| `conwy_wfd_rivers_2024_interim.csv` | 23 river waterbodies, 2024 interim classes |
| `conwy_wfd_rivers_2021_vs_2024.csv` | Matched 2021 vs 2024 comparison |
| `conwy_storm_overflows_edm_2024.csv` | 34 overflows in catchment polygons, 2024 spills and duration |
| `conwy_chemistry_2015_2025_clean.csv` | 8,151 clean chemistry results, with below-detection flag |
| `conwy_chemistry_station_summary_2015_2025.csv` | Per-station, per-determinand summary statistics |
| `conwy_chemistry_annual_river_medians.csv` | Pooled annual river medians (see caveats in Section 4.5) |
| `conwy_chemistry_key_stations_annual.csv` | Annual medians for the four key stations |

**Analysis (`analysis/`)** — `phase1_analysis.py` (stations, classification comparison, overflows, map and charts 1–4) and `phase2_analysis.py` (chemistry cleaning and analysis, charts 5–9). Both require Python 3 with pandas and matplotlib.

**Outputs (`outputs/`)** — the map and nine charts reproduced in this report as Figures 1–10, plus `phase1_summary.json` and `phase2_summary.json`.

**Working notes (`report/`)** — `phase1_findings.md` and `phase2_findings.md` record what was obtained, what failed, and the limitations identified at each stage.

To reproduce:

```bash
cd conwy-catchment-audit
python3 analysis/phase1_analysis.py
python3 analysis/phase2_analysis.py
```

Both scripts read from `data/raw/` and write to `data/clean/` and `outputs/`. No step requires paid data or an API key; the one manual step is the initial ShareFile download of the NRW chemistry files, for which there is no automated route.
