#!/usr/bin/env python3
"""
Conwy Catchment Pollution Audit - Phase 1
Downloads (already in data/raw) + cleans + analyses:
 1. NRW Water Quality Archive station locations (DataMapWales WFS)
 2. NRW WFD Cycle 3 river classifications: 2021 baseline + 2024 interim (DataMapWales WFS)
 3. Rivers Trust compilation of 2024 storm-overflow EDM annual returns (ArcGIS REST)
Raw sample-level chemistry (phosphate/ammonia concentrations) is in NRW's
ShareFile download; it could not be retrieved in this phase, so no
concentration statistics are claimed. Element status classes are used instead.
"""
import json, pathlib, re
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon
from matplotlib.collections import PatchCollection

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW, CLEAN, OUT = ROOT/"data/raw", ROOT/"data/clean", ROOT/"outputs"
CLEAN.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)

def load_geojson(name):
    return json.loads((RAW/name).read_text())["features"]

# ---------- 1. Stations ----------
feats = load_geojson("nrw_stations_bbox.geojson")
st = pd.DataFrame([f["properties"] for f in feats])
st["easting"] = pd.to_numeric(st["easting"], errors="coerce")
st["northing"] = pd.to_numeric(st["northing"], errors="coerce")
conwy_st = st[st["wfd_c2_mgt_catchment_name"]=="Conwy"].copy()
def years(s):
    return [int(y) for y in re.findall(r"\d{4}", str(s))]
conwy_st["first_year"] = conwy_st["sampling_years"].apply(lambda s: min(years(s)) if years(s) else None)
conwy_st["last_year"] = conwy_st["sampling_years"].apply(lambda s: max(years(s)) if years(s) else None)
conwy_st["n_years"] = conwy_st["sampling_years"].apply(lambda s: len(years(s)))
conwy_st["sampled_2015_2025"] = conwy_st["sampling_years"].apply(
    lambda s: any(2015 <= y <= 2025 for y in years(s)))
conwy_st.sort_values("station_number").to_csv(CLEAN/"conwy_stations.csv", index=False)
print(f"Stations in bbox: {len(st)} | Conwy management catchment: {len(conwy_st)}")
print("Conwy stations sampled in 2015-2025:", int(conwy_st['sampled_2015_2025'].sum()))
print("Status counts:\n", conwy_st["station_status"].value_counts(dropna=False))
print("Longest records:\n", conwy_st.nlargest(10,"n_years")[["station_number","station_name","first_year","last_year","n_years"]].to_string(index=False))

# ---------- 2. WFD classifications ----------
def wfd_df(fname, overall_col, ammonia_col):
    rows=[]
    for f in load_geojson(fname):
        p=f["properties"]
        if p.get("man_catch")!="Conwy":
            continue
        rows.append({
            "wbid":p.get("wbid"), "wb_name":p.get("wb_name"), "op_catch":p.get("op_catch"),
            "hm_desig":p.get("hm_desig"), "overall":p.get(overall_col),
            "ecological":p.get("ecological") or p.get("eco"), "chemical":p.get("chem"),
            "driving_element":p.get("driving_element"),
            "phosphate_p":p.get("p"), "phosphate_conf":p.get("p_conf"), "phosphate_roll":p.get("p_roll"),
            "ammonia":p.get(ammonia_col), "ammonia_conf":p.get(ammonia_col+"_conf"),
            "dissolved_oxygen":p.get("do"), "bod":p.get("bod"), "ph":p.get("ph"),
            "fish":p.get("fish"), "invertebrates":p.get("inverts"),
            "macrophytes_phytobenthos":p.get("mac_phyto"),
        })
    return pd.DataFrame(rows).drop_duplicates("wbid")

base = wfd_df("nrw_wfd_river_waterbodies_c3_baseline_classification_bbox.geojson","overallwb","nh3")
interim = wfd_df("nrw_wfd_c3_2024_interim_rivers_bbox.geojson","ov_wb","ammonia")
base.to_csv(CLEAN/"conwy_wfd_rivers_2021_baseline.csv", index=False)
interim.to_csv(CLEAN/"conwy_wfd_rivers_2024_interim.csv", index=False)
print(f"\nWFD Conwy river waterbodies: baseline2021={len(base)} interim2024={len(interim)}")
for label,df in [("2021 baseline",base),("2024 interim",interim)]:
    print(f"\n{label} overall:\n", df["overall"].value_counts(dropna=False).to_string())
    for col in ["phosphate_p","ammonia","dissolved_oxygen"]:
        print(f"{label} {col}:\n", df[col].value_counts(dropna=False).to_string())

merged = base.merge(interim, on=["wbid","wb_name"], suffixes=("_2021","_2024"), how="inner")
merged.to_csv(CLEAN/"conwy_wfd_rivers_2021_vs_2024.csv", index=False)
print("\nMatched waterbodies:", len(merged))
print("Overall change:\n", pd.crosstab(merged["overall_2021"], merged["overall_2024"]).to_string())
print("Phosphate change:\n", pd.crosstab(merged["phosphate_p_2021"].fillna("Not assessed/blank"),
                                         merged["phosphate_p_2024"].fillna("Not assessed/blank")).to_string())
below_good = interim[interim["phosphate_p"].isin(["Moderate","Poor","Bad"])]
print(f"\n2024 phosphate below Good: {len(below_good)} of {interim['phosphate_p'].notna().sum()} assessed")
print(below_good[["wb_name","op_catch","overall","phosphate_p","ammonia","driving_element"]].to_string(index=False))

# ---------- 3. Storm overflows (EDM 2024) inside Conwy river-catchment polygons ----------
def rings(geom):
    if not geom: return []
    if geom["type"]=="Polygon": return [geom["coordinates"][0]]
    if geom["type"]=="MultiPolygon": return [poly[0] for poly in geom["coordinates"]]
    return []
def pip(x,y,ring):
    inside=False; n=len(ring); j=n-1
    for i in range(n):
        xi,yi=ring[i][0],ring[i][1]; xj,yj=ring[j][0],ring[j][1]
        if ((yi>y)!=(yj>y)) and (x < (xj-xi)*(y-yi)/(yj-yi+1e-12)+xi):
            inside=not inside
        j=i
    return inside

catch_feats=[f for f in load_geojson("nrw_wfd_c3_2024_interim_river_catch_bbox.geojson")
             if f["properties"].get("man_catch")=="Conwy"]
polys=[]
for f in catch_feats:
    for r in rings(f["geometry"]):
        xs=[c[0] for c in r]; ys=[c[1] for c in r]
        polys.append((min(xs),min(ys),max(xs),max(ys),r,f["properties"].get("wb_name")))

edm_rows=[]
for f in load_geojson("rivers_trust_edm_2024_bbox.geojson"):
    p=f["properties"]; x,y=p.get("Eastings"),p.get("Northings")
    if x is None or y is None: continue
    wb=None
    for (x0,y0,x1,y1,r,name) in polys:
        if x0<=x<=x1 and y0<=y<=y1 and pip(x,y,r):
            wb=name; break
    if wb:
        edm_rows.append({
            "site_name":p.get("siteNameEA"), "permit":p.get("permitReferenceEA"),
            "water_company":p.get("waterCompanyName"), "easting":x, "northing":y,
            "counted_spills_2024":p.get("countedSpills"),
            "total_duration_hrs_2024":p.get("totalDurationAllSpillsHrs"),
            "edm_operation_percent":p.get("edmOperationPercent"),
            "local_authority":p.get("localAuthority"), "conwy_waterbody_catchment":wb,
        })
edm=pd.DataFrame(edm_rows).sort_values("counted_spills_2024",ascending=False)
edm.to_csv(CLEAN/"conwy_storm_overflows_edm_2024.csv", index=False)
print(f"\nEDM overflows inside Conwy catchment polygons: {len(edm)}")
if len(edm):
    print(edm[["counted_spills_2024","total_duration_hrs_2024"]].describe().to_string())
    print("Total counted spills:", edm["counted_spills_2024"].sum(),
          "| total duration hrs:", edm["total_duration_hrs_2024"].sum())
    print(edm.head(15).to_string(index=False))

# ---------- Charts ----------
order=["High","Good","Moderate","Poor","Bad"]
colours={"High":"#2c7fb8","Good":"#41ab5d","Moderate":"#fec44f","Poor":"#fe9929","Bad":"#d7301f"}

# Chart 1: overall status 2021 vs 2024
fig,ax=plt.subplots(figsize=(8,4.5))
for i,(label,df) in enumerate([("2021 baseline",base),("2024 interim",interim)]):
    counts=df["overall"].value_counts()
    left=0
    for s in order:
        v=int(counts.get(s,0))
        if v: ax.barh(i,v,left=left,color=colours[s],label=s if i==0 else None); ax.text(left+v/2,i,str(v),ha="center",va="center",fontsize=9)
        left+=v
ax.set_yticks([0,1]); ax.set_yticklabels(["2021 baseline","2024 interim"])
ax.set_xlabel("Conwy river waterbodies"); ax.set_title("WFD overall status, Conwy management catchment")
ax.legend(ncol=5,loc="lower center",bbox_to_anchor=(0.5,-0.28),frameon=False)
plt.tight_layout(); plt.savefig(OUT/"chart1_wfd_overall_2021_vs_2024.png",dpi=200); plt.close()

# Chart 2: element status 2024 (phosphate, ammonia, DO)
fig,ax=plt.subplots(figsize=(8,4.5))
elements=[("Phosphate (p)","phosphate_p"),("Ammonia","ammonia"),("Dissolved oxygen","dissolved_oxygen")]
for i,(label,col) in enumerate(elements):
    counts=interim[col].value_counts(); left=0
    for s in order:
        v=int(counts.get(s,0))
        if v: ax.barh(i,v,left=left,color=colours[s],label=s if i==0 else None); ax.text(left+v/2,i,str(v),ha="center",va="center",fontsize=9)
        left+=v
    na=int(interim[col].isna().sum())
    if na: ax.barh(i,na,left=left,color="#cccccc"); ax.text(left+na/2,i,f"n/a {na}",ha="center",va="center",fontsize=8)
ax.set_yticks(range(len(elements))); ax.set_yticklabels([e[0] for e in elements])
ax.set_xlabel("Conwy river waterbodies (2024 interim classification)")
ax.set_title("Physico-chemical element status, 2024 interim")
ax.legend(ncol=5,loc="lower center",bbox_to_anchor=(0.5,-0.28),frameon=False)
plt.tight_layout(); plt.savefig(OUT/"chart2_element_status_2024.png",dpi=200); plt.close()

# Chart 3: top storm overflows
if len(edm):
    top=edm.head(12).iloc[::-1]
    fig,ax=plt.subplots(figsize=(9,5.5))
    ax.barh(top["site_name"].str.slice(0,45), top["counted_spills_2024"], color="#8856a7")
    for i,v in enumerate(top["counted_spills_2024"]): ax.text(v+2,i,str(int(v)),va="center",fontsize=9)
    ax.set_xlabel("Counted spills in 2024 (12/24-hour counting method)")
    ax.set_title("Highest-spilling storm overflows in the Conwy catchment, 2024 EDM")
    plt.tight_layout(); plt.savefig(OUT/"chart3_top_storm_overflows_2024.png",dpi=200); plt.close()

    # Chart 4: spill count distribution
    fig,ax=plt.subplots(figsize=(8,4.5))
    ax.hist(edm["counted_spills_2024"].dropna(), bins=[0,10,20,40,60,100,150,250], color="#8856a7", edgecolor="white")
    ax.set_xlabel("Counted spills in 2024"); ax.set_ylabel("Storm overflows")
    ax.set_title("Distribution of 2024 spill counts, Conwy catchment overflows")
    plt.tight_layout(); plt.savefig(OUT/"chart4_spill_distribution_2024.png",dpi=200); plt.close()

# ---------- Map ----------
fig,ax=plt.subplots(figsize=(9,10))
patches=[]
for f in catch_feats:
    for r in rings(f["geometry"]):
        patches.append(MplPolygon(r,closed=True))
ax.add_collection(PatchCollection(patches,facecolor="#e5f5e0",edgecolor="#74c476",linewidth=0.5,alpha=0.9))
recent=conwy_st[conwy_st["sampled_2015_2025"]]
ax.scatter(recent["easting"],recent["northing"],s=14,color="#08519c",label=f"NRW sampling stations sampled 2015-2025 (n={len(recent)})",zorder=5)
if len(edm):
    sizes=20+edm["counted_spills_2024"].fillna(0)*1.2
    ax.scatter(edm["easting"],edm["northing"],s=sizes,color="#d7301f",alpha=0.55,
               label=f"Storm overflows, size = 2024 counted spills (n={len(edm)})",zorder=6)
ax.set_xlabel("Easting (British National Grid, m)"); ax.set_ylabel("Northing (m)")
ax.set_title("Conwy catchment: NRW sampling stations and 2024 storm overflows\n(green = WFD river waterbody catchments, Conwy management catchment)")
ax.set_aspect("equal"); ax.legend(loc="lower left",fontsize=8,framealpha=0.95)
plt.tight_layout(); plt.savefig(OUT/"map_conwy_stations_overflows.png",dpi=200); plt.close()

# summary json for report writing
summary={
 "stations_bbox":int(len(st)),"stations_conwy":int(len(conwy_st)),
 "stations_sampled_2015_2025":int(conwy_st["sampled_2015_2025"].sum()),
 "wfd_waterbodies_2021":int(len(base)),"wfd_waterbodies_2024":int(len(interim)),
 "overall_2021":base["overall"].value_counts(dropna=False).to_dict(),
 "overall_2024":interim["overall"].value_counts(dropna=False).to_dict(),
 "phosphate_2024":interim["phosphate_p"].value_counts(dropna=False).astype(str).to_dict(),
 "ammonia_2024":interim["ammonia"].value_counts(dropna=False).astype(str).to_dict(),
 "do_2024":interim["dissolved_oxygen"].value_counts(dropna=False).astype(str).to_dict(),
 "edm_overflows_in_catchment":int(len(edm)),
 "edm_total_spills_2024":float(edm["counted_spills_2024"].sum()) if len(edm) else 0,
 "edm_total_duration_hrs_2024":float(edm["total_duration_hrs_2024"].sum()) if len(edm) else 0,
}
# fix NaN keys
summary={k:( {str(kk):int(vv) for kk,vv in v.items()} if isinstance(v,dict) else v) for k,v in summary.items()}
(OUT/"phase1_summary.json").write_text(json.dumps(summary,indent=2))
print("\nSUMMARY",json.dumps(summary,indent=2))
