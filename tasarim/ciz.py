"""Kategori görsellerini çizer: kare SVG simge ve paylaşım kapağı (1200x630).

Yalnızca çizimleri değiştirmek istersen çalıştır:  python tasarim/ciz.py
Kapak PNG'leri için Microsoft Edge gerekir.
"""
import subprocess
import tempfile
import time
from pathlib import Path

Z, A, K = "#0d1019", "#C59D58", "#F5EFE0"
SIMGE = {
    # yükselen sütunlar ve logodaki ok
    "yatirim": f'''<path d="M58 146V120h18v26M91 146V104h18v42M124 146V88h18v58"/><path d="M46 146h108"/>
<path d="M56 100L122 58"/><path d="M144 44L115 50L128 70Z" fill="{A}" stroke="none"/>
<path d="M124 146V88h18v58" stroke="{K}"/>''',
    # çip ve içinde bağlantı
    "yapay-zeka": f'''<rect x="66" y="66" width="68" height="68" rx="5"/>
<path d="M82 66V48M100 66V48M118 66V48M82 152V134M100 152V134M118 152V134M66 82H48M66 100H48M66 118H48M152 82H134M152 100H134M152 118H134"/>
<path d="M86 114L100 88L114 114" stroke="{K}"/><circle cx="100" cy="86" r="6" fill="{A}" stroke="none"/>
<circle cx="86" cy="115" r="6" fill="{A}" stroke="none"/><circle cx="114" cy="115" r="6" fill="{A}" stroke="none"/>''',
    # İzmir Saat Kulesi ve deniz
    "ege": f'''<path d="M100 40V50M88 64Q88 50 100 50Q112 50 112 64M84 64H116M88 64V96M112 64V96M80 96H120M84 96V136M116 96V136"/>
<path d="M92 136V120Q92 110 100 110Q108 110 108 120V136"/><circle cx="100" cy="80" r="6" stroke="{K}" stroke-width="4"/>
<path d="M50 142q8.300-8 16.700 0t16.700 0t16.700 0t16.700 0t16.700 0t16.700 0"/>
<path d="M66 156q8.300-8 17 0t17 0t17 0t17 0" stroke="{K}"/>''',
    # basamaklar ve tepedeki bayrak
    "kurucu": f'''<path d="M46 146H72V126H94V106H116V86H146V146"/><path d="M46 146H154"/>
<path d="M130 86V42"/><path d="M130 44H156L148 54L156 64H130Z" fill="{A}" stroke="none"/>
<path d="M58 112L88 82" stroke="{K}"/><path d="M98 72L78 77L93 92Z" fill="{K}" stroke="none"/>''',
}


def cizim(ad):
    return (f'<g fill="none" stroke="{A}" stroke-width="6" stroke-linejoin="miter">'
            f'<circle cx="100" cy="100" r="86" stroke-width="5"/>{SIMGE[ad]}</g>')


if __name__ == "__main__":
    hedef = Path(__file__).resolve().parent / "gorsel"
    hedef.mkdir(exist_ok=True)
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    for ad in SIMGE:
        (hedef / f"{ad}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
            f'<rect width="200" height="200" fill="{Z}"/>{cizim(ad)}</svg>\n', encoding="utf-8")
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as g:
            sayfa = Path(g) / "k.html"
            sayfa.write_text(
                f'<body style="margin:0;background:{Z}"><svg xmlns="http://www.w3.org/2000/svg" '
                f'width="1200" height="630" viewBox="-300 -5 800 420" style="display:block">'
                f'<g transform="translate(-105 0) scale(2.05)">{cizim(ad)}</g></svg></body>', encoding="utf-8")
            subprocess.run([edge, "--headless=new", "--no-first-run", "--disable-gpu", "--hide-scrollbars",
                            f"--user-data-dir={g}/profil", "--window-size=1200,630",
                            f"--screenshot={hedef / (ad + '.png')}", sayfa.as_uri()],
                           check=True, capture_output=True, timeout=60)
            time.sleep(2)  # Edge dosyayı kapanırken yazar
        print(ad)
