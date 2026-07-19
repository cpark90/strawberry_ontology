#!/usr/bin/env python3
"""vnv: decision tree 임계값 underdetermination 측정.
각 임계 T가 분리하는 두 클래스의 실제 데이터 경계를 구해, 35/35를 재현하는 T의 유효범위(gap)를 보고한다.
gap이 넓으면 ANALYSIS §4의 특정 값(5.5·0.9·85 등)은 데이터가 못 박는 게 아니라 임의 선택.
재실행: python3 scratchpad/vnv_thresholds.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vnv_verify as V

fs = V.farms()
F = {fid: V.all_features(fid) for fid in fs}
exp = {fid: V.expected_dx(fid) for fid in fs}

def reaches(fid, upto_rule):
    """early-exit 순서상 fid가 해당 rule 테스트에 도달하는가 (그 앞 rule에서 안 잡힘)."""
    f = F[fid]; dt=f["FT_DAYTEMP"]; rh=f["FT_RH"]; rt=f["FT_RT"]
    rec=f["FT_REC"]; recmax=f["FT_REC_MAX"]; dH=f["FT_DH"]; lastH=f["FT_LASTH"]
    if upto_rule>=2 and (rt<9 or dt<13): return False           # R1에서 소진
    if upto_rule>=3 and (dH>5.5 and lastH>33): return False      # R2에서 소진
    if upto_rule>=4 and (dH<0 and lastH<14): return False        # R3에서 소진
    if upto_rule>=5 and (rec>0.9 or recmax>1.8): return False    # R4에서 소진
    return True

def gap(name, feat, direction, chosen, rule_reach, group_pred):
    """feat 값을, 도달 farm 중 group_pred(True=조건충족=진단A)로 갈라 경계 gap 계산.
    direction '<': 충족= 값<T. '>': 충족= 값>T."""
    vals_true=[]; vals_false=[]
    for fid in fs:
        if not reaches(fid, rule_reach): continue
        v=F[fid][feat]
        if v!=v: continue
        (vals_true if group_pred(fid) else vals_false).append((v,fid))
    if not vals_true or not vals_false:
        print(f"  {name}: (한쪽 클래스 없음 — 도달 farm true={len(vals_true)} false={len(vals_false)})"); return
    if direction=="<":
        hi_true=max(vals_true)      # 충족(값<T) 쪽 최댓값
        lo_false=min(vals_false)    # 미충족(값>=T) 쪽 최솟값
        lo,hi = hi_true[0], lo_false[0]
    else:
        lo_true=min(vals_true)
        hi_false=max(vals_false)
        lo,hi = hi_false[0], lo_true[0]
    width=hi-lo
    # chosen 위치: gap 안 몇 %
    pos = (chosen-lo)/width*100 if width>0 else float('nan')
    ok = lo < chosen <= hi if direction=="<" else lo <= chosen < hi
    print(f"  {name:26} 선택 T={chosen:<6} 유효gap=({lo:.3f}, {hi:.3f}) 폭={width:.3f} "
          f"위치={pos:4.0f}% {'재현OK' if ok else '재현X!'}  n_true={len(vals_true)} n_false={len(vals_false)}")

print(f"정답셋 {len(fs)} farm. 각 임계의 유효 gap(35/35 유지하는 T 범위)과 선택값 위치:\n")
print("[R1] 동해 분기")
gap("rt<9 (FT_RT)","FT_RT","<",9, 1, lambda fid: exp[fid]=="동해 (난방 실패)" and F[fid]["FT_RT"]<F[fid]["FT_DAYTEMP"]+99)
gap("daytemp<13 (FT_DAYTEMP)","FT_DAYTEMP","<",13, 1, lambda fid: exp[fid]=="동해 (난방 실패)")
print("[R2] 영양생장 과다 분기 (R1 통과 farm)")
gap("dH>5.5 (FT_DH)","FT_DH",">",5.5, 2, lambda fid: exp[fid]=="영양생장 과다")
gap("lastH>33 (FT_LASTH)","FT_LASTH",">",33, 2, lambda fid: exp[fid]=="영양생장 과다")
print("[R3] 생육정체 분기 (R1,R2 통과)")
gap("dH<0 (FT_DH)","FT_DH","<",0, 3, lambda fid: exp[fid] in ("뿌리 발육 부진","영양생장 부족"))
gap("lastH<14 (FT_LASTH)","FT_LASTH","<",14, 3, lambda fid: exp[fid] in ("뿌리 발육 부진","영양생장 부족"))
print("[R3a] 뿌리 발육 부진 vs 영양생장 부족 (R3 도달)")
gap("rec>0.9 (FT_REC)","FT_REC",">",0.9, 99, lambda fid: exp[fid]=="뿌리 발육 부진")  # R3 farm만: 아래서 필터
print("[R4] 고EC 분기 (R1-3 통과)")
gap("rec>0.9 (FT_REC)","FT_REC",">",0.9, 4, lambda fid: exp[fid] in ("기형과 생리장해","칼슘부족 / 잎끝마름"))
gap("rec_max>1.8 (FT_REC_MAX)","FT_REC_MAX",">",1.8, 4, lambda fid: exp[fid] in ("기형과 생리장해","칼슘부족 / 잎끝마름"))
print("[R4a] 기형과 vs 칼슘부족 (R4 도달)")
gap("daytemp>20 (FT_DAYTEMP)","FT_DAYTEMP",">",20, 4, lambda fid: exp[fid]=="기형과 생리장해")
print("[R5] 병해 분기 (R1-4 통과) — 단일 feature 근사")
gap("rh>85 탄저 (FT_RH)","FT_RH",">",85, 5, lambda fid: exp[fid]=="탄저병 발생 위험")
gap("daytemp>23.5 탄저 (FT_DAYTEMP)","FT_DAYTEMP",">",23.5, 5, lambda fid: exp[fid]=="탄저병 발생 위험")
