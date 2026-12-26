# Conwy Catchment Pollution Audit

An independent pollution audit of the River Conwy catchment, North Wales, built entirely from public data.

**Live dashboard:** https://yovraj-geoenv.github.io/conwy-catchment-audit/

By Yovraj — MBA Environmental Management (Bangor University), BSc Geology, Graduate Member of ISEP.

## What this is

I combined Natural Resources Wales (NRW) water quality monitoring, Water Framework Directive (WFD) Cycle 3 classifications and 2024 storm-overflow spill data to ask where pollution pressure actually sits in the Conwy catchment — and where the evidence is weaker than it first looks.

This is an independent portfolio project, not commissioned work.

## Key findings

- **The main River Conwy is in good shape on phosphate** — median levels around 0.01 mg/l from upstream to downstream. The pressure is specific, not general: two lowland tributaries, Nant Garreg Ddu (median 0.042 mg/l) and especially Nant y Fedw (0.109 mg/l, above the indicative good-status level every year sampled). Nant y Fedw is also the catchment's only Poor phosphate classification.
- **Ammonia and dissolved oxygen are not holding Conwy waterbodies back** — High or Good everywhere assessed. Phosphate is the weak element, but it was only assessed in 10 of 23 waterbodies in 2024, down from 21 in 2021. Fewer bad results there is a coverage change, not an improvement.
- **Storm overflows inside the catchment spilled 2,058 times in 2024**, totalling about 27,700 hours — but the most frequent spillers are in the uplands, where river phosphate is low. Where frequent spills and poor phosphate overlap (Nant y Fedw, Hiraethlyn) is where I would investigate first. Co-location is a question, not a conclusion: spill duration is not pollutant load.

## Data

- 8,151 NRW water quality results (2015–2025), 120 stations
- WFD Cycle 3 classifications for 23 river waterbodies (2021 baseline, 2024 interim)
- 2024 storm-overflow Event Duration Monitoring records for 34 overflows in the catchment

Cleaned datasets are in [`data/`](data/), analysis code in [`analysis/`](analysis/), and the full technical report in [`report/`](report/).

## Limitations

44% of phosphate results were below the detection limit, monitoring effort changed substantially between 2015 and 2025 (so pooled "trends" would mislead), and spill duration is not pollutant load. The report sets out what the data cannot support alongside the findings.

## Sources

- Natural Resources Wales Water Quality Archive (via DataMapWales), Open Government Licence
- Natural Resources Wales WFD Cycle 3 classifications
- Storm-overflow Event Duration Monitoring 2024 (Rivers Trust compilation of water company returns)
