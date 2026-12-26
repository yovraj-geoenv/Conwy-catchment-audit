"""Phase 2: NRW sample-level chemistry, Conwy, 2015-2025.
Real downloaded ShareFile CSVs only. Excludes deviating_result=Yes.
Below-detection-limit ('<' sign): value used at half the stated limit for
statistics, flagged in outputs; share of censored values reported.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data/raw/sharefile"
CLEAN = ROOT / "data/clean"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

FILES = [
    RAW / "Conwy_2010_2019/Conwy_2010_01_01_to_2019_12_31_Water_Quality_Archive.csv",
    RAW / "Conwy_2020_2029/Conwy_2020_01_01_to_2029_12_31_Water_Quality_Archive.csv",
]
# parameter_shortname -> (short label, determinand as named in data)
DETS = {
    "0180": "Orthophosphate reactive as P (mg/l)",
    "0111": "Ammoniacal nitrogen as N (mg/l)",
    "0116": "Total oxidised nitrogen as N (mg/l)",  # nitrate+nitrite; no nitrate-only determinand in archive
    "9901": "Dissolved oxygen (% saturation)",
    "9924": "Dissolved oxygen as O2 (mg/l)",
    "0135": "Suspended solids at 105C (mg/l)",
}
KEY_STATIONS = {
    "S25364": "R. Conwy, Gower Bridge",
    "S25001": "R. Conwy at Railway Bridge",
    "S26285": "Nant Garreg Ddu",
    "S28204": "Nant y Fedw u/s Afon Dulas",
}

df = pd.concat(
    [pd.read_csv(f, encoding="utf-8-sig", low_memory=False,
                 dtype={"station_number": str, "parameter_shortname": str})
     for f in FILES], ignore_index=True)
total_rows = len(df)
df["sampling_datetime"] = pd.to_datetime(df["sampling_datetime"], errors="coerce")
df["year"] = df["sampling_datetime"].dt.year
df["sample_value"] = pd.to_numeric(df["sample_value"], errors="coerce")

tgt = pd.read_csv(CLEAN / "conwy_phase2_target_stations.csv",
                  dtype={"station_number": str})
type_map = dict(zip(tgt.station_number, tgt.type_guess))

d = df[df.year.between(2015, 2025)
       & df.station_number.isin(tgt.station_number)
       & df.parameter_shortname.isin(DETS)].copy()
n_before = len(d)
dev = d.deviating_result.eq("Yes")
n_dev = int(dev.sum())
d = d[~dev].copy()
d["determinand"] = d.parameter_shortname.map(DETS)
d["station_type_guess"] = d.station_number.map(type_map)
d["censored_below_dl"] = d.sign.eq("<")
# half-limit substitution, transparent
d["value_used"] = np.where(d.censored_below_dl, d.sample_value / 2, d.sample_value)

cols = ["station_number", "station_name", "station_type_guess", "easting",
        "northing", "sampling_datetime", "year", "sampling_medium",
        "sampling_reason", "parameter_shortname", "parameter_name",
        "determinand", "sample_value", "sign", "censored_below_dl",
        "value_used", "unit_symbol", "deviating_result"]
d[cols].sort_values(["station_number", "sampling_datetime"]).to_csv(
    CLEAN / "conwy_chemistry_2015_2025_clean.csv", index=False)

# per-station summary (river/other only for headline table; all in csv)
def summ(g):
    return pd.Series({
        "station_name": g.station_name.mode().iat[0],
        "type_guess": g.station_type_guess.iat[0],
        "n": len(g), "n_censored": int(g.censored_below_dl.sum()),
        "median": g.value_used.median(), "mean": g.value_used.mean(),
        "p90": g.value_used.quantile(0.9), "max": g.value_used.max(),
        "first_year": int(g.year.min()), "last_year": int(g.year.max()),
    })

summary = (d.groupby(["station_number", "determinand"]).apply(summ)
           .reset_index())
summary.to_csv(CLEAN / "conwy_chemistry_station_summary_2015_2025.csv", index=False)

river = d[d.station_type_guess == "river/other"]
annual = (river.groupby(["determinand", "year"])
          .agg(n=("value_used", "size"), median=("value_used", "median"),
               censored=("censored_below_dl", "sum"),
               stations=("station_number", "nunique")).reset_index())
annual.to_csv(CLEAN / "conwy_chemistry_annual_river_medians.csv", index=False)

key_annual = (d[d.station_number.isin(KEY_STATIONS)]
              .groupby(["station_number", "determinand", "year"])
              .agg(n=("value_used", "size"), median=("value_used", "median"))
              .reset_index())
key_annual.to_csv(CLEAN / "conwy_chemistry_key_stations_annual.csv", index=False)

# --- charts ---
plt.rcParams.update({"figure.dpi": 150, "font.size": 9})

# 1: annual river medians, phosphate + ammonia (twin panels)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharex=True)
for ax, det, thresh, tlab in [
    (axes[0], DETS["0180"], 0.05, "indicative ~0.05 mg/l\ngood-status level*"),
    (axes[1], DETS["0111"], 0.3, "indicative ~0.3 mg/l\ngood-status level*"),
]:
    a = annual[annual.determinand == det]
    ax.plot(a.year, a['median'], marker="o")
    ax.axhline(thresh, color="grey", ls="--", lw=1)
    ax.text(2015.1, thresh, tlab, va="bottom", fontsize=7, color="grey")
    ax.set_title(det, fontsize=9)
    ax.set_xlabel("Year"); ax.grid(alpha=.3)
axes[0].set_ylabel("Annual median, river stations")
fig.suptitle("Conwy river stations: annual median concentrations, 2015–2025\n"
             "*WFD phosphate/ammonia standards are site-specific; line is indicative only")
fig.tight_layout(); fig.savefig(OUT / "chart5_annual_medians_phosphate_ammonia.png"); plt.close(fig)

# 2: key stations phosphate annual medians
fig, ax = plt.subplots(figsize=(9, 3.8))
for sid, label in KEY_STATIONS.items():
    a = key_annual[(key_annual.station_number == sid)
                   & (key_annual.determinand == DETS["0180"])]
    if len(a):
        ax.plot(a.year, a['median'], marker="o", label=f"{label} ({sid})")
ax.axhline(0.05, color="grey", ls="--", lw=1)
ax.text(2015.1, 0.05, "indicative ~0.05 mg/l good-status level*", va="bottom", fontsize=7, color="grey")
ax.set_ylabel("Annual median orthophosphate as P (mg/l)")
ax.set_xlabel("Year"); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.set_title("Orthophosphate at four long-record Conwy river stations, 2015–2025")
fig.tight_layout(); fig.savefig(OUT / "chart6_key_stations_phosphate.png"); plt.close(fig)

# 3: per-station phosphate medians, river stations with n>=8, ranked
p = summary[(summary.determinand == DETS["0180"]) & (summary.type_guess == "river/other")
            & (summary.n >= 8)].sort_values("median")
fig, ax = plt.subplots(figsize=(9, max(3.5, 0.32 * len(p))))
ax.barh(p.station_name + " (" + p.station_number + ")", p['median'])
ax.axvline(0.05, color="grey", ls="--", lw=1)
ax.set_xlabel("Median orthophosphate reactive as P, 2015–2025 (mg/l)")
ax.set_title("River-station phosphate medians (n≥8 samples); dashed line indicative only*")
ax.grid(axis="x", alpha=.3)
fig.tight_layout(); fig.savefig(OUT / "chart7_station_phosphate_medians.png"); plt.close(fig)

# 4: sample counts by year/determinand (monitoring effort / anomaly check)
cnt = d.groupby(["year", "determinand"]).size().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(9, 3.8))
cnt.plot(kind="bar", stacked=True, ax=ax)
ax.set_ylabel("Samples (target stations)")
ax.set_title("Chemistry samples per year by determinand, 2015–2025\n(note low 2016–2021 effort; 2015 and 2022–2025 much higher)")
ax.legend(fontsize=7, ncol=2)
fig.tight_layout(); fig.savefig(OUT / "chart8_samples_per_year.png"); plt.close(fig)

# 5: DO % saturation annual median + SS median
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharex=True)
for ax, det in [(axes[0], DETS["9901"]), (axes[1], DETS["0135"])]:
    a = annual[annual.determinand == det]
    ax.plot(a.year, a['median'], marker="o")
    ax.set_title(det, fontsize=9); ax.set_xlabel("Year"); ax.grid(alpha=.3)
axes[0].set_ylabel("Annual median, river stations")
fig.suptitle("Conwy river stations: dissolved oxygen and suspended solids, 2015–2025")
fig.tight_layout(); fig.savefig(OUT / "chart9_annual_medians_do_ss.png"); plt.close(fig)

stats = {
    "total_rows_both_files": int(total_rows),
    "filtered_rows_before_deviating_exclusion": int(n_before),
    "deviating_excluded": n_dev,
    "clean_rows": int(len(d)),
    "stations_with_data": int(d.station_number.nunique()),
    "river_stations_with_data": int(river.station_number.nunique()),
    "years": [int(d.year.min()), int(d.year.max())],
    "by_determinand": d.groupby("determinand").agg(
        n=("value_used", "size"), censored=("censored_below_dl", "sum"),
        stations=("station_number", "nunique")).round(3).to_dict("index"),
    "river_median_all_years": river.groupby("determinand").value_used.median().round(4).to_dict(),
    "key_stations_phosphate": {
        sid: {
            "name": KEY_STATIONS[sid],
            "n": int(len(d[(d.station_number == sid) & (d.determinand == DETS["0180"])])),
            "median": (float(d[(d.station_number == sid) & (d.determinand == DETS["0180"])].value_used.median())
                       if len(d[(d.station_number == sid) & (d.determinand == DETS["0180"])]) else None),
        } for sid in KEY_STATIONS},
    "worst_river_phosphate_medians_n8": p.tail(8)[["station_number", "station_name", "n", "median"]]
        .round(4).to_dict("records"),
    "annual_river": annual.round(4).to_dict("records"),
}
(OUT / "phase2_summary.json").write_text(json.dumps(stats, indent=1, default=str))
print(json.dumps(stats, indent=1, default=str)[:6000])
