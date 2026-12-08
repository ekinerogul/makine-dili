#!/usr/bin/env python3
"""C: Makinenin Dili — Sezon 1 oyun derleyicisi.

Kullanım:
  python3 derle.py                 # ../tr/oyun_b*.json dosyalarını gömer -> index.html
  python3 derle.py --dil en        # ../en/ verisi + sablon.en.html (İngilizce arayüz)
  python3 derle.py --dil en --veri tr   # İngilizce arayüzü Türkçe veriyle dene (çeviri bitmeden test)
  python3 derle.py --ornek         # ornek_bolum.json ile derler
  python3 derle.py --gcc           # ek olarak 'main' içeren kodları gcc ile derlemeyi dener
  python3 derle.py --zorla         # doğrulama hatası olsa da index.html yazar
  python3 derle.py -o yol.html     # çıktı yolu
  python3 derle.py --yalniz-dogrula  # yazmadan yalnız doğrular

Çıkış kodu: hata varsa 1, yoksa 0. Uyarılar çıkışı etkilemez.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

KOK = os.path.dirname(os.path.abspath(__file__))
DIZI = os.path.dirname(KOK)
SABLONLAR = {"tr": os.path.join(KOK, "sablon.html"), "en": os.path.join(KOK, "sablon.en.html")}
YER_TUTUCU = "/*__BOLUMLER__*/[]"

YERLER = {"deniz-oda", "ekran-ici", "kiyi-feneri", "sis", "arsiv", "liman", "gumruk",
          "tercume", "dokumhane", "rihtim", "main-kapisi", "bellek-sokagi", "carsi", "islemci"}
KONUSANLAR = {"anlatici", "arsivci", "deniz", "bayt", "kazim", "dilek", "riza", "saat", "kapi", "sis"}
DUYGULAR = {"notr", "sevinc", "saskin", "kizgin", "dusunceli", "gergin"}
TURLER = {"coktan", "bit", "sirala", "bosluk", "hata", "eslestir", "cikti"}
YASAKLAR = {
    "tr": ["kolay", "basit", "sadece", "herkes bilir", "Yanlış!", "Maalesef"],
    "en": ["easy", "simple", "just", "obviously", "everyone knows", "Wrong!", "Unfortunately"],
}
YASAK = YASAKLAR["tr"]
BIT_RE = re.compile(r"^[01]{8}$")


class Rapor:
    def __init__(self):
        self.hatalar = []
        self.uyarilar = []

    def hata(self, yer, msg):
        self.hatalar.append(f"{yer}: {msg}")

    def uyari(self, yer, msg):
        self.uyarilar.append(f"{yer}: {msg}")


def metin_tara(r, yer, metin):
    if not isinstance(metin, str):
        return
    low = metin.lower()
    for y in YASAK:
        yl = y.lower()
        sinir = r"(?![a-z])" if y[-1].isalpha() and YASAK is YASAKLAR["en"] else ""
        if re.search(r"(?<![a-zçğıöşü])" + re.escape(yl) + sinir, low):
            r.uyari(yer, f"ton: yasak kalıp '{y}'")
    if "!!" in metin:
        r.uyari(yer, "ton: ard arda ünlem")


def satirlari_dogrula(r, yer, satirlar, bos_olabilir=False):
    if not isinstance(satirlar, list):
        r.hata(yer, "satır listesi bir dizi olmalı")
        return
    if not satirlar and not bos_olabilir:
        r.hata(yer, "satır listesi boş")
    for i, s in enumerate(satirlar):
        sy = f"{yer}[{i}]"
        if not isinstance(s, dict):
            r.hata(sy, "satır bir nesne olmalı")
            continue
        k = s.get("k")
        if k not in KONUSANLAR:
            r.hata(sy, f"geçersiz konuşan k={k!r}")
        m = s.get("m")
        if not isinstance(m, str) or not m.strip():
            r.hata(sy, "m (metin) boş ya da yok")
        else:
            metin_tara(r, sy, m)
            if len(m) > 360:
                r.uyari(sy, f"uzun satır ({len(m)} karakter); bölmeyi düşün")
        if "d" in s and s["d"] is not None and s["d"] not in DUYGULAR:
            r.hata(sy, f"geçersiz duygu d={s['d']!r}")
        if "bit" in s and s["bit"] is not None:
            if k != "bayt":
                r.hata(sy, "bit alanı yalnız bayt için")
            if not isinstance(s["bit"], str) or not BIT_RE.match(s["bit"]):
                r.hata(sy, f"bit 8 haneli 0/1 olmalı: {s['bit']!r}")
        bilinmeyen = set(s) - {"k", "m", "d", "bit"}
        if bilinmeyen:
            r.uyari(sy, f"bilinmeyen alan(lar): {sorted(bilinmeyen)}")


def secenek_indeks(r, yer, b, alan="dogru", liste="secenekler"):
    sec = b.get(liste)
    if not isinstance(sec, list) or len(sec) < 2:
        r.hata(yer, f"{liste} en az 2 öğeli dizi olmalı")
        return None
    for i, s in enumerate(sec):
        if not isinstance(s, str) or not s.strip():
            r.hata(yer, f"{liste}[{i}] boş")
    d = b.get(alan)
    if not isinstance(d, int) or not (0 <= d < len(sec)):
        r.hata(yer, f"{alan} geçerli bir indeks değil: {d!r}")
        return None
    if len(set(sec)) != len(sec):
        r.hata(yer, f"{liste} içinde tekrar eden seçenek var")
    return d


def bulmaca_dogrula(r, yer, b):
    if not isinstance(b, dict):
        r.hata(yer, "bulmaca nesne olmalı")
        return None
    tur = b.get("tur")
    if tur not in TURLER:
        r.hata(yer, f"geçersiz bulmaca türü {tur!r}")
        return None
    for alan in ("soru", "ipucu", "aciklama", "kitapRef"):
        if not isinstance(b.get(alan), str) or not b.get(alan).strip():
            r.hata(yer, f"bulmaca.{alan} eksik")
    for alan in ("soru", "ipucu", "aciklama"):
        metin_tara(r, f"{yer}.{alan}", b.get(alan))
    satirlari_dogrula(r, f"{yer}.basari", b.get("basari", []), bos_olabilir=True)
    if not b.get("basari"):
        r.uyari(yer, "basari satırı yok")

    if tur in ("coktan", "cikti"):
        d = secenek_indeks(r, yer, b)
        if tur == "cikti" and not isinstance(b.get("kod"), str):
            r.hata(yer, "cikti bulmacasında kod gerekli")
        yt = b.get("yanlisTepki")
        if yt is not None:
            if not isinstance(yt, dict):
                r.hata(yer, "yanlisTepki nesne olmalı")
            else:
                for anahtar, satirlar in yt.items():
                    if not anahtar.isdigit() or int(anahtar) >= len(b.get("secenekler", [])):
                        r.hata(yer, f"yanlisTepki anahtarı geçersiz: {anahtar!r}")
                    elif d is not None and int(anahtar) == d:
                        r.hata(yer, "yanlisTepki doğru seçeneğe verilmiş")
                    satirlari_dogrula(r, f"{yer}.yanlisTepki.{anahtar}", satirlar)
    elif tur == "bit":
        bas, hed = b.get("baslangic"), b.get("hedef")
        for ad, v in (("baslangic", bas), ("hedef", hed)):
            if not isinstance(v, str) or not BIT_RE.match(v):
                r.hata(yer, f"{ad} 8 haneli 0/1 olmalı: {v!r}")
        if bas == hed:
            r.hata(yer, "baslangic ile hedef aynı")
        if isinstance(hed, str) and BIT_RE.match(hed) and hed in (b.get("soru") or ""):
            r.uyari(yer, "soru hedef deseni ele veriyor (sayı/karakter olarak söylenmeli)")
    elif tur == "sirala":
        og = b.get("ogeler")
        if not isinstance(og, list) or not (3 <= len(og) <= 6):
            r.hata(yer, "ogeler 3–6 öğeli dizi olmalı")
        elif len(set(og)) != len(og):
            r.hata(yer, "ogeler içinde tekrar var")
    elif tur == "bosluk":
        kod, kabul = b.get("kod"), b.get("kabul")
        if not isinstance(kod, str):
            r.hata(yer, "bosluk bulmacasında kod gerekli")
        elif not isinstance(kabul, list) or not all(isinstance(k, list) and k and all(isinstance(x, str) for x in k) for k in kabul):
            r.hata(yer, "kabul, dizi dizisi olmalı: [[\"int\"], [\";\"]]")
        elif kod.count("___") != len(kabul):
            r.hata(yer, f"koddaki ___ sayısı ({kod.count('___')}) kabul uzunluğuyla ({len(kabul)}) eşleşmiyor")
    elif tur == "hata":
        kod = b.get("kod")
        if not isinstance(kod, str):
            r.hata(yer, "hata bulmacasında kod gerekli")
        else:
            n = len(kod.split("\n"))
            hs = b.get("hataSatiri")
            if not isinstance(hs, int) or not (1 <= hs <= n):
                r.hata(yer, f"hataSatiri 1..{n} arasında olmalı: {hs!r}")
            elif not kod.split("\n")[hs - 1].strip():
                r.hata(yer, "hataSatiri boş bir satırı gösteriyor")
        secenek_indeks(r, yer, b)
    elif tur == "eslestir":
        c = b.get("ciftler")
        if not isinstance(c, list) or not (3 <= len(c) <= 5) or not all(isinstance(x, list) and len(x) == 2 for x in c):
            r.hata(yer, "ciftler 3–5 adet [sol, sağ] çifti olmalı")
        else:
            soller = [x[0] for x in c]
            saglar = [x[1] for x in c]
            if len(set(soller)) != len(soller) or len(set(saglar)) != len(saglar):
                r.hata(yer, "eslestir: sol ya da sağ öğeler tekrar ediyor")
    return tur


def bolum_dogrula(r, bolum, dosya):
    ad = os.path.basename(dosya)
    if not isinstance(bolum, dict):
        r.hata(ad, "kök nesne olmalı")
        return
    for alan, tip in (("no", int), ("ad", str), ("ozet", str), ("baslangic", str),
                      ("sahneler", list), ("akilda", list), ("fragman", str), ("kitap", list)):
        if not isinstance(bolum.get(alan), tip):
            r.hata(ad, f"zorunlu alan eksik ya da türü yanlış: {alan}")
    no = bolum.get("no")
    if isinstance(no, int) and not (1 <= no <= 6):
        r.hata(ad, f"no 1..6 olmalı: {no}")
    sahneler = bolum.get("sahneler") or []
    ids = {}
    for i, s in enumerate(sahneler):
        sid = s.get("id") if isinstance(s, dict) else None
        if not isinstance(sid, str):
            r.hata(ad, f"sahneler[{i}] id yok")
            continue
        if sid in ids:
            r.hata(ad, f"tekrarlanan sahne id: {sid}")
        ids[sid] = s
    if bolum.get("baslangic") not in ids:
        r.hata(ad, f"baslangic var olmayan sahneyi gösteriyor: {bolum.get('baslangic')!r}")

    turler = []
    bit_cikti = False
    nuller = []
    for sid, s in ids.items():
        yer = f"{ad}:{sid}"
        if s.get("yer") not in YERLER:
            r.hata(yer, f"geçersiz yer {s.get('yer')!r}")
        if not isinstance(s.get("baslik"), str) or not s["baslik"].strip():
            r.hata(yer, "baslik eksik")
        if not isinstance(s.get("kitapRef"), str):
            r.uyari(yer, "kitapRef yok")
        satirlari_dogrula(r, f"{yer}.satirlar", s.get("satirlar"))
        n = len(s.get("satirlar") or [])
        if n and not (4 <= n <= 14):
            r.uyari(yer, f"satır sayısı {n} (önerilen 4–14)")
        if s.get("kod") is not None and not isinstance(s.get("kod"), str):
            r.hata(yer, "kod string ya da null olmalı")
        sec = s.get("secim")
        if sec is not None:
            if not isinstance(sec, dict) or not isinstance(sec.get("secenekler"), list) or len(sec["secenekler"]) < 2:
                r.hata(yer, "secim.secenekler en az 2 öğe olmalı")
            else:
                for j, se in enumerate(sec["secenekler"]):
                    if not isinstance(se.get("m"), str):
                        r.hata(yer, f"secim.secenekler[{j}].m eksik")
                    satirlari_dogrula(r, f"{yer}.secim[{j}].tepki", se.get("tepki", []), bos_olabilir=True)
                    g = se.get("git")
                    if g is not None and g not in ids:
                        r.hata(yer, f"secim git var olmayan sahne: {g!r}")
        b = s.get("bulmaca")
        if b is not None:
            t = bulmaca_dogrula(r, f"{yer}.bulmaca", b)
            if t:
                turler.append(t)
                bit_cikti = bit_cikti or t in ("bit", "cikti")
        nx = s.get("sonraki", "__yok__")
        if nx == "__yok__":
            r.hata(yer, "sonraki alanı yok (son sahnede null olmalı)")
        elif nx is None:
            nuller.append(sid)
        elif nx not in ids:
            r.hata(yer, f"sonraki var olmayan sahne: {nx!r}")
        bilinmeyen = set(s) - {"id", "yer", "baslik", "kitapRef", "satirlar", "kod", "secim", "bulmaca", "sonraki"}
        if bilinmeyen:
            r.uyari(yer, f"bilinmeyen alan(lar): {sorted(bilinmeyen)}")
    if not nuller:
        r.hata(ad, "hiçbir sahne kapanışa (sonraki: null) gitmiyor")
    elif len(nuller) > 1:
        r.uyari(ad, f"birden çok son sahne: {nuller}")

    # erişilebilirlik
    gorulen, yigin = set(), [bolum.get("baslangic")]
    while yigin:
        x = yigin.pop()
        if x not in ids or x in gorulen:
            continue
        gorulen.add(x)
        s = ids[x]
        if s.get("sonraki"):
            yigin.append(s["sonraki"])
        if isinstance(s.get("secim"), dict):
            for se in s["secim"].get("secenekler", []):
                if isinstance(se, dict) and se.get("git"):
                    yigin.append(se["git"])
    erisilmez = [x for x in ids if x not in gorulen]
    if erisilmez:
        r.hata(ad, f"başlangıçtan ulaşılamayan sahneler: {erisilmez}")
    # sonsuz döngü: kapanışa ulaşılabiliyor mu
    if nuller and not any(n in gorulen for n in nuller):
        r.hata(ad, "başlangıçtan kapanışa ulaşılamıyor")

    if not (4 <= len(turler) <= 6):
        r.uyari(ad, f"bulmaca sayısı {len(turler)} (şema: 4–6)")
    if len(set(turler)) < 3:
        r.uyari(ad, f"en az 3 farklı bulmaca türü önerilir (şu an {sorted(set(turler))})")
    if not bit_cikti:
        r.uyari(ad, "bölümde bit ya da cikti bulmacası yok")
    ak = bolum.get("akilda") or []
    if not (3 <= len(ak) <= 6):
        r.uyari(ad, f"akilda madde sayısı {len(ak)} (önerilen 3–6)")


TERM_RE = re.compile(r"^(\$ |/usr/bin/ld|collect2|[\w./-]+\.(c|o|h|s):|In file included|[\w./-]+: In function)")


def c_parcasi(kod):
    """Kod + terminal çıktısı karışık panellerde yalnız C kısmını döndürür."""
    satirlar = []
    for l in kod.split("\n"):
        if TERM_RE.match(l):
            break
        satirlar.append(l)
    return "\n".join(satirlar).strip()


def gcc_dene(r, bolum, ad):
    kodlar = []
    for s in bolum.get("sahneler", []):
        if isinstance(s.get("kod"), str):
            kodlar.append((s["id"], s["kod"]))
        b = s.get("bulmaca") or {}
        if b.get("tur") in ("cikti", "hata") and isinstance(b.get("kod"), str):
            kodlar.append((s["id"] + "." + b["tur"], b["kod"]))
        if b.get("tur") == "bosluk" and isinstance(b.get("kod"), str) and b.get("kabul"):
            k = b["kod"]
            for cev in b["kabul"]:
                k = k.replace("___", cev[0], 1)
            kodlar.append((s["id"] + ".bosluk", k))
    with tempfile.TemporaryDirectory() as td:
        for etiket, tam in kodlar:
            kod = c_parcasi(tam)
            # panelde derleyici hatası da gösteriliyorsa, kodun derlenmemesi bekleniyordur
            if "error:" in tam[len(kod):] and not etiket.endswith(".hata"):
                etiket += ".hata"
            if "main" not in kod:
                continue
            yol = os.path.join(td, "x.c")
            with open(yol, "w", encoding="utf-8") as f:
                f.write(kod + "\n")
            p = subprocess.run(["gcc", "-std=c17", "-Wall", "-Wextra", "-c", yol, "-o", os.path.join(td, "x.o")],
                               capture_output=True, text=True)
            beklenen_hata = etiket.endswith(".hata")
            if beklenen_hata and "main" not in kod:
                continue
            if p.returncode != 0 and not beklenen_hata:
                r.hata(f"{ad}:{etiket}", "gcc derleyemedi:\n" + p.stderr.strip())
            elif p.returncode == 0 and beklenen_hata:
                r.uyari(f"{ad}:{etiket}", "hata göstermesi beklenen kod gcc ile hatasız derleniyor (anlam hatası olabilir; kontrol et)")
            elif p.stderr.strip() and not beklenen_hata:
                r.uyari(f"{ad}:{etiket}", "gcc uyarısı (bilinçliyse sorun yok):\n" + p.stderr.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ornek", action="store_true", help="ornek_bolum.json ile derle")
    ap.add_argument("--gcc", action="store_true", help="kodları gcc ile derlemeyi dene")
    ap.add_argument("--zorla", action="store_true", help="hata olsa da yaz")
    ap.add_argument("--yalniz-dogrula", action="store_true", help="yazmadan doğrula")
    ap.add_argument("-o", "--cikti", default=os.path.join(KOK, "index.html"))
    ap.add_argument("--dil", choices=sorted(SABLONLAR), default="tr", help="arayüz dili (şablon + ton denetimi)")
    ap.add_argument("--veri", choices=sorted(SABLONLAR), default=None, help="veri klasörü dili (varsayılan: --dil)")
    a = ap.parse_args()
    global YASAK
    veri_dil = a.veri or a.dil
    YASAK = YASAKLAR[veri_dil]
    sablon_yol = SABLONLAR[a.dil]
    print(f"Dil: arayüz={a.dil}, veri={veri_dil}")

    if a.ornek:
        dosyalar = [os.path.join(KOK, "ornek_bolum.json")]
    else:
        dosyalar = sorted(glob.glob(os.path.join(DIZI, veri_dil, "oyun_b*.json")))
    r = Rapor()
    bolumler = []
    for d in dosyalar:
        try:
            with open(d, encoding="utf-8") as f:
                b = json.load(f)
        except Exception as e:  # noqa
            r.hata(os.path.basename(d), f"JSON okunamadı: {e}")
            continue
        bolum_dogrula(r, b, d)
        if a.gcc:
            gcc_dene(r, b, os.path.basename(d))
        bolumler.append(b)
    bolumler.sort(key=lambda b: b.get("no", 99) if isinstance(b.get("no"), int) else 99)
    nolar = [b.get("no") for b in bolumler]
    if len(set(nolar)) != len(nolar):
        r.hata("derleme", f"aynı no'lu birden çok bölüm: {nolar}")
    if not bolumler:
        r.hata("derleme", "hiç bölüm bulunamadı")

    print(f"Bölümler: {', '.join(str(n) for n in nolar) or '-'}  ({len(dosyalar)} dosya)")
    for u in r.uyarilar:
        print("UYARI  " + u)
    for h in r.hatalar:
        print("HATA   " + h)
    print(f"{len(r.hatalar)} hata, {len(r.uyarilar)} uyarı")

    if a.yalniz_dogrula:
        return 1 if r.hatalar else 0
    if r.hatalar and not a.zorla:
        print("index.html yazılmadı (--zorla ile yazdırabilirsin).")
        return 1

    with open(sablon_yol, encoding="utf-8") as f:
        sablon = f.read()
    if YER_TUTUCU not in sablon:
        print("HATA   şablonda yer tutucu bulunamadı: " + YER_TUTUCU)
        return 1
    veri = json.dumps(bolumler, ensure_ascii=False, separators=(",", ":"))
    veri = veri.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    html = sablon.replace(YER_TUTUCU, veri, 1)
    with open(a.cikti, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Yazıldı: {a.cikti} ({len(html.encode('utf-8')) // 1024} KB)")
    return 1 if r.hatalar else 0


if __name__ == "__main__":
    sys.exit(main())
