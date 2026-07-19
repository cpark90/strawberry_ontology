#!/usr/bin/env python3
# vnv 검증: feature 계산 + decision tree 재현율 + 수치 대조
import csv, os, re, glob
from collections import defaultdict

BASE = "/media/cpark/FileStorage/projects/ontology_straw/reference/online2"
DATA = os.path.join(BASE, "data")
ANS90 = os.path.join(BASE, "answers/reference_answers/score90")

def farms():
    fs = []
    with open(os.path.join(BASE, "example_set/case_list.csv")) as f:
        for r in csv.DictReader(f):
            fs.append(r["farm_id"])
    return fs

def hour_of(ts):
    # 'YYYY-MM-DD HH:MM:SS'
    return int(ts[11:13])

def env_features(fid):
    files = sorted(glob.glob(os.path.join(DATA, "E_environment", f"{fid}_z*.csv")))
    day_t=[]; night_t=[]; rh=[]; co2=[]; day_rh=[]; night_rh=[]
    # per-zone for label recompute
    zvals=defaultdict(lambda: defaultdict(list))
    for fp in files:
        z = re.search(r"_z(\d)\.csv$", fp).group(1)
        with open(fp) as f:
            for r in csv.DictReader(f):
                try:
                    t=float(r["inside_temp_c"]); h=float(r["inside_humidity_pct"]); c=float(r["co2_ppm"])
                except: continue
                hr=hour_of(r["timestamp"])
                day = 6<=hr<18
                if day: day_t.append(t); day_rh.append(h)
                else: night_t.append(t); night_rh.append(h)
                rh.append(h); co2.append(c)
                zvals[z]["temp"].append(t); zvals[z]["rh"].append(h); zvals[z]["co2"].append(c)
                if day: zvals[z]["day_t"].append(t)
                else: zvals[z]["night_t"].append(t)
    m=lambda x: sum(x)/len(x) if x else float('nan')
    return dict(FT_DAYTEMP=m(day_t), FT_NIGHTTEMP=m(night_t), FT_RH=m(rh), FT_CO2=m(co2),
               FT_DAY_RH=m(day_rh), FT_NIGHT_RH=m(night_rh)), zvals

def root_features(fid):
    rt=[]; rwc=[]; ec=[]; zec=defaultdict(list); zrt=defaultdict(list); zwc=defaultdict(list)
    with open(os.path.join(DATA, "R_rootzone/root_data.csv")) as f:
        for r in csv.DictReader(f):
            if r["farm_id"]!=fid: continue
            try:
                t=float(r["substrate_temp_c"]); w=float(r["substrate_water_content_pct"]); e=float(r["substrate_ec_ds_m"])
            except: continue
            z=r["zone_id"]
            rt.append(t); rwc.append(w); ec.append(e)
            zec[z].append(e); zrt[z].append(t); zwc[z].append(w)
    m=lambda x: sum(x)/len(x) if x else float('nan')
    zonemean_ec={z:m(v) for z,v in zec.items()}
    rec_max = max(zonemean_ec.values()) if zonemean_ec else float('nan')
    zvals={z:dict(rt=m(zrt[z]), wc=m(zwc[z]), ec=m(zec[z])) for z in zec}
    return dict(FT_RT=m(rt), FT_RWC=m(rwc), FT_REC=m(ec), FT_REC_MAX=rec_max), zvals

def growth_features(fid):
    # per zone: first & last plant_height
    zrows=defaultdict(list)
    with open(os.path.join(DATA, "G_growth/growth_data.csv")) as f:
        for r in csv.DictReader(f):
            if r["farm_id"]!=fid: continue
            zrows[r["zone_id"]].append(r)
    dHs=[]; lastHs=[]
    for z,rows in zrows.items():
        rows.sort(key=lambda x:x["observation_date"])
        try:
            h0=float(rows[0]["plant_height_cm"]); h1=float(rows[-1]["plant_height_cm"])
            dHs.append(h1-h0); lastHs.append(h1)
        except: pass
    m=lambda x: sum(x)/len(x) if x else float('nan')
    return dict(FT_DH=m(dHs), FT_LASTH=m(lastHs), FT_LASTH_MAX=max(lastHs) if lastHs else float('nan'))

def actuator_features(fid):
    files = sorted(glob.glob(os.path.join(DATA, "A_actuator", f"{fid}_z*.csv")))
    cols=["fcu_fan","fcu_pump","circulation_fan","co2_supply","nutrient_solution_system"]
    acc=defaultdict(list)
    for fp in files:
        with open(fp) as f:
            for r in csv.DictReader(f):
                for c in cols:
                    try: acc[c].append(float(r[c]))
                    except: pass
    m=lambda x: sum(x)/len(x) if x else float('nan')
    return {c: (m(acc[c])/201*100 if acc[c] else float('nan')) for c in cols}

def classify(F):
    dt=F["FT_DAYTEMP"]; nt=F["FT_NIGHTTEMP"]; rh=F["FT_RH"]; rt=F["FT_RT"]
    rec=F["FT_REC"]; recmax=F["FT_REC_MAX"]; dH=F["FT_DH"]; lastH=F["FT_LASTH"]
    if rt<9 or dt<13: return "동해 (난방 실패)","R1"
    if dH>5.5 and lastH>33: return "영양생장 과다","R2"
    if dH<0 and lastH<14:
        if rec>0.9: return "뿌리 발육 부진","R3a"
        return "영양생장 부족","R3b"
    if rec>0.9 or recmax>1.8:
        if dt>20: return "기형과 생리장해","R4a"
        return "칼슘부족 / 잎끝마름","R4b"
    if rh>85 and dt>23.5: return "탄저병 발생 위험","R5a"
    if rh>79 and dt>19: return "흰가루병 발생 위험","R5b"
    if rh>76 and dt<18: return "잿빛곰팡이병 발생 위험","R5c"
    return "정상 운영","R6"

def expected_dx(fid):
    fp=os.path.join(ANS90, f"{fid}_answer.txt")
    txt=open(fp).read()
    m=re.search(r"종합 진단은 '([^']+)'", txt)
    if m: return m.group(1)
    if "정상 운영입니다" in txt or "종합 판단은 정상 운영" in txt: return "정상 운영"
    return "?PARSE?"

def all_features(fid):
    e,_=env_features(fid); r,_=root_features(fid); g=growth_features(fid); a=actuator_features(fid)
    F={}; F.update(e); F.update(r); F.update(g); F.update(a); return F

if __name__=="__main__":
    fs=farms()
    ok=0; fails=[]
    print(f"{'farm':9} {'exp':22} {'got':22} {'rule':5} {'dt':6}{'nt':6}{'rh':6}{'rt':6}{'rec':6}{'recmx':6}{'dH':7}{'lastH':7}")
    for fid in fs:
        F=all_features(fid)
        got,rule=classify(F)
        exp=expected_dx(fid)
        match = (got==exp)
        if match: ok+=1
        else: fails.append((fid,exp,got,rule,F))
        flag="" if match else "  <<<MISMATCH"
        print(f"{fid:9} {exp:22} {got:22} {rule:5} {F['FT_DAYTEMP']:6.2f}{F['FT_NIGHTTEMP']:6.2f}{F['FT_RH']:6.1f}{F['FT_RT']:6.2f}{F['FT_REC']:6.2f}{F['FT_REC_MAX']:6.2f}{F['FT_DH']:7.2f}{F['FT_LASTH']:7.1f}{flag}")
    print(f"\n재현율: {ok}/{len(fs)}")
    if fails:
        print("\n=== 불일치 상세 ===")
        for fid,exp,got,rule,F in fails:
            print(f"{fid}: expected='{exp}' got='{got}' via {rule}")
            print(f"   dt={F['FT_DAYTEMP']:.2f} nt={F['FT_NIGHTTEMP']:.2f} rh={F['FT_RH']:.2f} rt={F['FT_RT']:.2f} rec={F['FT_REC']:.3f} recmax={F['FT_REC_MAX']:.3f} dH={F['FT_DH']:.2f} lastH={F['FT_LASTH']:.2f} lastHmax={F['FT_LASTH_MAX']:.2f}")
