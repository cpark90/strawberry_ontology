#!/usr/bin/env python3
# 라벨 임계 검증: score90 인용 zone의 (라벨;수치) 파싱 → 라벨별 값 분포 경계 역산
# → ontology rules/label-thresholds.md 후보 [L,U]와 대조, outlier(전이구간 진입) 관측
import os, re, glob
from collections import defaultdict
BASE="/media/cpark/FileStorage/projects/ontology_straw/reference/online2"
ANS=os.path.join(BASE,"answers/reference_answers/score90")

# label -> (field, direction)  direction: 'low' = 값<임계, 'high' = 값>임계
LABELMAP={
 "CO2 부족":("co2","low"),"고습":("rh","high"),"야간 저온":("night","low"),
 "배지 함수율 낮음":("wc","low"),"배지 EC 낮음":("ec_low","low"),"근권 저온":("rt","low"),"배지 EC 높음":("ec_high","high"),
 "CO2 공급 낮음":("co2s","low"),"FCU 장시간 가동":("fcu","high"),"순환팬 낮음":("circ","low"),
}
# ontology 후보 [L,U]
ONTO={"co2":(495.4,508.4),"rh":(64.8,72.1),"night":(6.67,8.96),"wc":(44.0,None),
      "ec_low":(0.46,0.51),"rt":(11.61,12.09),"ec_high":(1.21,1.51),"co2s":(None,1.19),
      "fcu":(47.9,64.3),"circ":(1.49,5.06)}

# 값 있는 라벨/비라벨 수집
labeled=defaultdict(list); unlabeled=defaultdict(list)

def cited_labels(seg):
    return [l.strip() for l in seg.split(",")]

for fp in glob.glob(os.path.join(ANS,"*_answer.txt")):
    txt=open(fp).read()
    # env
    for m in re.finditer(r"Z\d\(([^;]*);\s*주간\s*([\-\d.]+)℃,\s*야간\s*([\-\d.]+)℃,\s*RH\s*([\-\d.]+)%,\s*CO2\s*([\-\d.]+)\s*ppm\)", txt):
        labs=cited_labels(m.group(1)); vals=dict(night=float(m.group(3)),rh=float(m.group(4)),co2=float(m.group(5)))
        for fld,val in vals.items():
            lab=[k for k,(f,_) in LABELMAP.items() if f==fld]
            for L in lab:
                (labeled if L in labs else unlabeled)[fld].append(val)
    # root
    for m in re.finditer(r"Z\d\(([^;]*);\s*배지온\s*([\-\d.]+)℃,\s*수분\s*([\-\d.]+)%,\s*EC\s*([\-\d.]+)\s*dS/m\)", txt):
        labs=cited_labels(m.group(1)); rt=float(m.group(2));wc=float(m.group(3));ec=float(m.group(4))
        (labeled if "근권 저온" in labs else unlabeled)["rt"].append(rt)
        (labeled if "배지 함수율 낮음" in labs else unlabeled)["wc"].append(wc)
        (labeled if "배지 EC 낮음" in labs else unlabeled)["ec_low"].append(ec)
        (labeled if "배지 EC 높음" in labs else unlabeled)["ec_high"].append(ec)
    # ctrl
    for m in re.finditer(r"Z\d\(([^;]*);\s*FCU\s*([\-\d.]+)%,\s*순환팬\s*([\-\d.]+)%,\s*CO2공급\s*([\-\d.]+)%,\s*차광\s*([\-\d.]+)%\)", txt):
        labs=cited_labels(m.group(1)); fcu=float(m.group(2));circ=float(m.group(3));co2s=float(m.group(4))
        (labeled if "FCU 장시간 가동" in labs else unlabeled)["fcu"].append(fcu)
        (labeled if "순환팬 낮음" in labs else unlabeled)["circ"].append(circ)
        (labeled if "CO2 공급 낮음" in labs else unlabeled)["co2s"].append(co2s)

print(f"{'field':8}{'dir':5}{'n_lab':6}{'n_unlab':8}{'obs_boundary(sep)':28}{'onto[L,U]':18}{'overlap?':9}")
for fld,(L,U) in ONTO.items():
    dirn=[d for (f,d) in LABELMAP.values() if f==fld][0]
    lv=sorted(labeled[fld]); uv=sorted(unlabeled[fld])
    if dirn=="low":
        # labeled 값이 작아야, unlabeled 값이 커야
        lo = max(lv) if lv else None   # labeled 최대
        hi = min(uv) if uv else None   # unlabeled 최소
    else:
        lo = max(uv) if uv else None   # unlabeled 최대
        hi = min(lv) if lv else None   # labeled 최소
    overlap = ""
    if lo is not None and hi is not None:
        overlap = "OVERLAP" if lo>hi else "clean"
    obs=f"[{'' if lo is None else round(lo,2)},{'' if hi is None else round(hi,2)}]"
    ontostr=f"[{L},{U}]"
    print(f"{fld:8}{dirn:5}{len(lv):6}{len(uv):8}{obs:28}{ontostr:18}{overlap:9}")

# 후보 임계 3종 직접 검증
print("\n=== 후보 임계 직접 검증 (task 예시) ===")
def chk(fld,thr,dirn,name):
    lv=labeled[fld]; uv=unlabeled[fld]
    if dirn=="low":
        wrong_lab=[v for v in lv if v>=thr]; wrong_unlab=[v for v in uv if v<thr]
    else:
        wrong_lab=[v for v in lv if v<=thr]; wrong_unlab=[v for v in uv if v>thr]
    print(f"{name}: 임계 {thr} ({dirn}) | labeled n={len(lv)} 위반={len(wrong_lab)} {sorted(wrong_lab)[:5]} | unlabeled n={len(uv)} 위반={len(wrong_unlab)} {sorted(wrong_unlab)[:5]}")
chk("co2",500,"low","CO2부족<500")
chk("rt",12,"low","근권저온<12")
chk("ec_low",0.5,"low","EC낮음<0.5")
chk("rh",72.1,"high","고습>72.1(U)")
chk("night",8.96,"low","야간저온<8.96(U)")
