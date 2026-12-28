"""Eski GitHub Pages adresi için yönlendirme sayfaları üretir.

site/ klasöründeki her sayfanın yerine, yeni adresteki karşılığına giden küçük
bir sayfa yazar. Siteden kalkmış eski linkleri 404.html yakalar.
Kullanım: SITE_URL=https://... python3 yonlendir.py
"""
import html
import json
import os
import shutil
from pathlib import Path

KOK = Path(__file__).parent
SITE, HEDEF = KOK / "site", KOK / "yonlendirme"
YENI = os.environ["SITE_URL"].rstrip("/")

SAYFA = """<!doctype html>
<html lang="tr">
<meta charset="utf-8">
<title>Sıfırdan Ölçeğe Haber taşındı</title>
<link rel="canonical" href="{adres}">
<script>{betik}</script>
<meta http-equiv="refresh" content="1; url={adres}">
<p>Site taşındı: <a href="{adres}">{adres}</a></p>
</html>
"""


def yaz(yol, adres, betik):
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(SAYFA.format(adres=html.escape(adres), betik=betik), encoding="utf-8", newline="\n")


if HEDEF.exists():
    shutil.rmtree(HEDEF)
sayfalar = sorted(SITE.rglob("*.html"))
if not sayfalar:
    raise SystemExit("HATA: site/ içinde sayfa yok; önce haber.py çalışmalı.")
for s in sayfalar:
    yol = s.relative_to(SITE).as_posix()
    adres = f"{YENI}/" + ("" if yol == "index.html" else yol)
    yaz(HEDEF / yol, adres, f"location.replace({json.dumps(adres)}+location.search+location.hash)")
# github.io/<depo>/<yol> -> yeni adres/<yol>
yaz(HEDEF / "404.html", f"{YENI}/",
    f"location.replace({json.dumps(YENI + '/')}+location.pathname.split('/').slice(2).join('/')"
    "+location.search+location.hash)")
print(f"{len(sayfalar)} sayfa yönlendirildi.")
