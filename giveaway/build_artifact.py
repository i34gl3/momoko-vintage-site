#!/usr/bin/env python3
"""Inline the images and strip the document wrapper so index.html can be published as an Artifact fragment.
usage: build_artifact.py OUT.html"""
import base64, re, sys, pathlib
here = pathlib.Path(__file__).parent
src = (here / "index.html").read_text(encoding="utf-8")
for name, mime in [("logo.png", "image/png"), ("voucher-hu.webp", "image/webp"), ("voucher-en.webp", "image/webp")]:
    b64 = base64.b64encode((here / "img" / name).read_bytes()).decode()
    src = src.replace(f"img/{name}", f"data:{mime};base64,{b64}")
head = re.search(r"<head>(.*?)</head>", src, re.S).group(1)
body = re.search(r"<body>(.*)</body>", src, re.S).group(1)
head = re.sub(r'\s*<meta charset[^>]*>', '', head)
head = re.sub(r'\s*<meta name="viewport"[^>]*>', '', head)
pathlib.Path(sys.argv[1]).write_text(head.strip() + "\n" + body.strip() + "\n", encoding="utf-8")
print("wrote", sys.argv[1], len(src)//1024, "KB")
