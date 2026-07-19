#!/usr/bin/env python3
# grounding 대조: ontology 인용 10건이 실제 ref_text 해당 page에 있는지
import re
RT="/media/cpark/FileStorage/projects/ontology_straw/scratchpad/ref_text/"
def pages(fn):
    return open(RT+fn, encoding="utf-8", errors="replace").read().split("\f")
P1=pages("pdf1.txt"); P3=pages("pdf3.txt")
PDF2=open(RT+"pdf2_clean.txt",encoding="utf-8",errors="replace").read()
def norm(s): return re.sub(r"\s+","",s)
# (pdf, page, quote, 검색조각) — 조각은 quote에서 공백/구두점 제거 후 부분열
SAMPLES=[
 (1,17,"저온한계 지온 12~13℃로 생육이상이 생김","저온한계지온12~13"),
 (1,1,"관리적온: 낮 25℃전후, 밤 10℃전후","낮25℃전후"),
 (1,2,"30℃이상 고온과 5℃ 이하에서 생육이 정지됨","5℃이하에서생육"),
 (1,6,"정식후 초기에 질소질 비료 흡수가 많으면 영양생장에 치중한다","질소질비료흡수가많으면"),
 (1,16,"0도에서는 꽃가루가 동해를 받아 수정능력을 상실한다","꽃가루가동해를받아"),
 (1,88,"고온다습한 환경에 지속되면 발생이 많아진다","고온다습"),
 (1,42,"적정 초장은 25센치를 기준으로 한다","적정초장은25"),
 (3,29,"토양산도 교정: 약 6.0 이상","토양산도교정"),
 (3,28,"신생엽의 세포발달 저하","신생엽의세포발달"),
 (3,27,"물관부 수액에서의 칼슘 이동","물관부"),
 (2,13,"근권부 농도↑ → 개별원소 과잉장해","근권부"),
 (2,33,"시비량이 지나치게 부족할 때","시비량이지나치게부족"),
]
def check_page(P,page,frag):
    idx=page  # \f split: P[k] = page k? page1 usually P[0]. pdftotext: first FF at end of p1 → P[0]=p1
    hits=[]
    for k in range(max(0,page-2),min(len(P),page+1)):
        if frag in norm(P[k]): hits.append(k+1)  # k+1 = page number if P[0]=p1
    return hits
print(f"{'cite':12}{'frag':26}{'found_page':16}{'status'}")
for pdf,page,quote,frag in SAMPLES:
    fn=norm(frag)
    if pdf==1: hits=check_page(P1,page,fn)
    elif pdf==3: hits=check_page(P3,page,fn)
    else:
        hits=["(anywhere)" if fn in norm(PDF2) else None]
        hits=[h for h in hits if h]
    exp=f"PDF{pdf} p{page}"
    ok = bool(hits) and (pdf==2 or page in hits or any(abs(h-page)<=1 for h in hits))
    st = "OK" if ok else ("OFF-PAGE:"+str(hits) if hits else "NOT FOUND")
    print(f"{exp:12}{frag[:24]:26}{str(hits):16}{st}")
