#!/usr/bin/env python3
"""about_strawberry2.pdf (스캔 93p) → 텍스트. tesseract(kor+eng) + 270° 회전.
다단 스프레드는 270° 회전 시 tesseract 레이아웃 분석이 본문을 정확히 읽는다(경험적).
사용: python ocr_pdf2_tess.py [start] [end] [rot]   # rot 기본 270
출력: scratchpad/ref_text/pdf2.txt (페이지 마커)
"""
import glob, os, sys, subprocess, tempfile, time
from PIL import Image

BASE = "/media/cpark/FileStorage/projects/ontology_straw/scratchpad"
IMG_DIR = f"{BASE}/ref_text/pdf2_img"
OUT = f"{BASE}/ref_text/pdf2.txt"
TESS = "/home/cpark/anaconda3/envs/pororo_ocr/bin/tesseract"
TD = f"{BASE}/tessdata"

start = int(sys.argv[1]) if len(sys.argv) > 1 else 1
end = int(sys.argv[2]) if len(sys.argv) > 2 else 999
rot = int(sys.argv[3]) if len(sys.argv) > 3 else 270

def ocr_page(img_path):
    im = Image.open(img_path)
    if rot:
        im = im.rotate(rot, expand=True)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        tmp = tf.name
    im.save(tmp)
    try:
        out = subprocess.run(
            [TESS, tmp, "stdout", "-l", "kor+eng", "--tessdata-dir", TD, "--psm", "3"],
            capture_output=True, text=True, timeout=180)
        return out.stdout
    finally:
        os.unlink(tmp)

imgs = sorted(glob.glob(os.path.join(IMG_DIR, "p-*.png")))
sel = [(int(os.path.basename(p).split("-")[1].split(".")[0]), p) for p in imgs]
sel = [(n, p) for n, p in sel if start <= n <= end]
print(f"[tess] {len(sel)} pages (p{start}-{end}) rot={rot}", flush=True)

mode = "w" if start == 1 else "a"
with open(OUT, mode, encoding="utf-8") as f:
    for i, (pageno, img) in enumerate(sel, 1):
        t0 = time.time()
        try:
            text = ocr_page(img)
        except Exception as e:
            text = f"[OCR ERROR: {e}]"
        f.write(f"===== PDF2 PAGE {pageno} =====\n")
        f.write(text.strip() + "\n\n")
        f.flush()
        print(f"[tess] page {pageno} ({i}/{len(sel)}) {len(text)} chars {time.time()-t0:.1f}s", flush=True)

print("[tess] DONE ->", OUT, flush=True)
