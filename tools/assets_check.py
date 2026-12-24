#!/usr/bin/env python3
"""Check of the source images under `assets/pdf_images/`.

Every image link of a unit of knowledge and of `assets/pdf_images/README.md` resolves to a file, and every image file is linked
from at least one of them. The exit code is 1 on a dangling link or an unlinked file.

Usage: python3 tools/assets_check.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "assets", "pdf_images")
IMAGE_LINK = re.compile(r"\]\(([^)]*assets/pdf_images/(PDF\d+)/([^)]+?\.(?:jpg|png|jpeg)))\)", re.I)
LOCAL_LINK = re.compile(r"\]\(((PDF\d+)/([^)]+?\.(?:jpg|png|jpeg)))\)", re.I)


def main():
    on_disk = set()
    for source in sorted(os.listdir(IMAGES)):
        folder = os.path.join(IMAGES, source)
        if os.path.isdir(folder):
            on_disk |= {f"{source}/{name}" for name in os.listdir(folder) if name.lower().endswith((".jpg", ".png", ".jpeg"))}
    linked = {}
    documents = glob.glob(os.path.join(ROOT, "ontology", "**", "*.md"), recursive=True)
    for path in documents + [os.path.join(IMAGES, "README.md")]:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        pattern = LOCAL_LINK if path.startswith(IMAGES) else IMAGE_LINK
        for match in pattern.finditer(text):
            linked.setdefault(f"{match.group(2)}/{os.path.basename(match.group(3))}", []).append(os.path.relpath(path, ROOT))
    dangling = sorted(set(linked) - on_disk)
    unlinked = sorted(on_disk - set(linked))
    for key in dangling:
        print(f"FAIL {key}: linked from {', '.join(sorted(set(linked[key])))} and absent on disk")
    for key in unlinked:
        print(f"FAIL {key}: on disk and linked from no document")
    print(f"assets: {len(on_disk)} image files, {len(linked)} linked, {len(dangling)} dangling, {len(unlinked)} unlinked")
    return 1 if dangling or unlinked else 0


if __name__ == "__main__":
    sys.exit(main())
