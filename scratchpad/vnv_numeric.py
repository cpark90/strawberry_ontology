#!/usr/bin/env python3
# 표본 farm 3개: 정답 보고서 인용 zone 수치 vs 재계산 대조
import csv, os, re, glob
from collections import defaultdict
BASE="/media/cpark/FileStorage/projects/ontology_straw/reference/online2"
DATA=os.path.join(BASE,"data")

def hour_of(ts): return int(ts[11:13])
def m(x): return sum(x)/len(x) if x else float('nan')

def zone_env(fid,z):
    fp=os.path.join(DATA,"E_environment",f"{fid}_z{z}.csv")
    dt=[];nt=[];rh=[];co2=[]
    with open(fp) as f:
        for r in csv.DictReader(f):
            t=float(r["inside_temp_c"]);h=float(r["inside_humidity_pct"]);c=float(r["co2_ppm"]);hr=hour_of(r["timestamp"])
            (dt if 6<=hr<18 else nt).append(t); rh.append(h); co2.append(c)
    return dict(day=m(dt),night=m(nt),rh=m(rh),co2=m(co2))

def zone_root(fid,z):
    rt=[];wc=[];ec=[]
    with open(os.path.join(DATA,"R_rootzone/root_data.csv")) as f:
        for r in csv.DictReader(f):
            if r["farm_id"]!=fid or r["zone_id"]!=str(z): continue
            rt.append(float(r["substrate_temp_c"]));wc.append(float(r["substrate_water_content_pct"]));ec.append(float(r["substrate_ec_ds_m"]))
    return dict(rt=m(rt),wc=m(wc),ec=m(ec))

def zone_ctrl(fid,z):
    fp=os.path.join(DATA,"A_actuator",f"{fid}_z{z}.csv")
    acc=defaultdict(list)
    with open(fp) as f:
        for r in csv.DictReader(f):
            for c in ["fcu_fan","circulation_fan","co2_supply","shade_screen"]:
                acc[c].append(float(r[c]))
    return dict(fcu=m(acc["fcu_fan"])/201*100, circ=m(acc["circulation_fan"])/201*100,
                co2s=m(acc["co2_supply"])/201*100, shade=m(acc["shade_screen"]))

def zone_growth(fid,z):
    rows=[]
    with open(os.path.join(DATA,"G_growth/growth_data.csv")) as f:
        for r in csv.DictReader(f):
            if r["farm_id"]!=fid or r["zone_id"]!=str(z): continue
            rows.append(r)
    rows.sort(key=lambda x:x["observation_date"])
    dh=float(rows[-1]["plant_height_cm"])-float(rows[0]["plant_height_cm"])
    dleaf=int(rows[-1]["leaf_count"])-int(rows[0]["leaf_count"])
    dcrown=float(rows[-1]["crown_diameter_mm"])-float(rows[0]["crown_diameter_mm"])
    return dict(dh=dh,dleaf=dleaf,dcrown=dcrown)

# (farm, zone, 인용값들) — 정답 보고서에서 추출
CHECKS=[
 ("F135380",4,dict(day=10.46,night=3.38,rh=84.57,co2=471.11,rt=4.24,wc=43.52,ec=0.39,fcu=39.58,circ=0.0,co2s=0.6,shade=29.17)),
 ("F135380",2,dict(day=9.0,night=5.15,rh=71.86,co2=434.85,rt=7.38,wc=40.77,ec=0.37,fcu=68.75,circ=70.54,co2s=0.6,shade=16.99)),
 ("F135380",1,dict(dh=3.65,dleaf=0,dcrown=0.03)),
 ("F135380",3,dict(dh=3.07,dleaf=1,dcrown=-1.74)),
]

def show(fid):
    print(f"\n### {fid} score90 인용 대조")
    for f,z,exp in CHECKS:
        if f!=fid: continue
        got={}
        if any(k in exp for k in ("day","night","rh","co2")): got.update(zone_env(f,z))
        if any(k in exp for k in ("rt","wc","ec")): got.update(zone_root(f,z))
        if any(k in exp for k in ("fcu","circ","co2s","shade")): got.update(zone_ctrl(f,z))
        if any(k in exp for k in ("dh","dleaf","dcrown")): got.update(zone_growth(f,z))
        for k,ev in exp.items():
            gv=got.get(k)
            diff=abs(gv-ev)
            mark="OK" if diff<0.05 else ("~" if diff<0.5 else "MISMATCH")
            print(f"  Z{z} {k:7} 인용={ev:8} 계산={gv:8.2f} Δ={diff:6.3f} {mark}")

# 추가 표본 2개: F814133(기형과), F385790(탄저) — daytemp/rh/ec 인용 대조는 answer 파싱
def parse_and_check(fid):
    txt=open(os.path.join(BASE,"answers/reference_answers/score90",f"{fid}_answer.txt")).read()
    # 환경 인용: Zx(...; 주간 A℃, 야간 B℃, RH C%, CO2 D ppm)
    print(f"\n### {fid} 환경 인용 자동파싱 대조")
    for mobj in re.finditer(r"Z(\d)\([^;]*;\s*주간\s*([\d.]+)℃,\s*야간\s*([\d.]+)℃,\s*RH\s*([\d.]+)%,\s*CO2\s*([\d.]+)\s*ppm\)", txt):
        z,day,night,rh,co2=mobj.group(1),float(mobj.group(2)),float(mobj.group(3)),float(mobj.group(4)),float(mobj.group(5))
        got=zone_env(fid,z)
        for k,ev in [("day",day),("night",night),("rh",rh),("co2",co2)]:
            gv=got[k];diff=abs(gv-ev);mark="OK" if diff<0.05 else ("~" if diff<0.5 else "MISMATCH")
            print(f"  Z{z} {k:6} 인용={ev:8} 계산={gv:8.2f} Δ={diff:6.3f} {mark}")
        break  # 첫 인용 zone만

show("F135380")
parse_and_check("F814133")
parse_and_check("F385790")
