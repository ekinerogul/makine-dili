#!/usr/bin/env python3
"""C: Makinenin Dili / The Machine's Language — Sezon 1 derleyicisi.

Kullanım:
    python3 derle.py              # docs/index.html (Türkçe) ve docs/en/index.html (English)
    python3 derle.py --gcc        # oyundaki C kodlarını ayrıca gcc ile de dener
    python3 derle.py --en-yedek   # İngilizce veri eksikse İngilizce arayüzü Türkçe veriyle derler (yalnız test için)

docs/ klasörü GitHub Pages ile doğrudan yayınlanabilir.
"""
import glob
import os
import subprocess
import sys

KOK = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(KOK, "docs")
MOTOR = os.path.join(KOK, "dizi", "motor")
BOLUM_SAYISI = 6


def derle(dil, cikti, veri=None):
    arg = [sys.executable, os.path.join(MOTOR, "derle.py"), "--dil", dil, "-o", cikti]
    if veri:
        arg += ["--veri", veri]
    if "--gcc" in sys.argv:
        arg.append("--gcc")
    print(f"\n== dil={dil}" + (f" (veri={veri})" if veri else "") + f" -> {os.path.relpath(cikti, KOK)}")
    if subprocess.run(arg, cwd=MOTOR).returncode:
        sys.exit(f"Derleme durdu: {dil}")


def main():
    os.makedirs(os.path.join(DOCS, "en"), exist_ok=True)
    derle("tr", os.path.join(DOCS, "index.html"))
    en_dosyalar = glob.glob(os.path.join(KOK, "dizi", "en", "oyun_b*.json"))
    if len(en_dosyalar) >= BOLUM_SAYISI:
        derle("en", os.path.join(DOCS, "en", "index.html"))
    elif "--en-yedek" in sys.argv:
        print(f"\nUYARI: dizi/en/ içinde {len(en_dosyalar)}/{BOLUM_SAYISI} bölüm var; "
              "İngilizce arayüz Türkçe veriyle derleniyor (yalnız test için).")
        derle("en", os.path.join(DOCS, "en", "index.html"), veri="tr")
    else:
        sys.exit(f"dizi/en/ içinde {len(en_dosyalar)}/{BOLUM_SAYISI} bölüm var. "
                 "Test için --en-yedek ile derleyebilirsin.")
    print("\nHazır: docs/index.html, docs/en/index.html")


if __name__ == "__main__":
    main()
