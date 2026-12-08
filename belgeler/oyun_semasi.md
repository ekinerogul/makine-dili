# Oyun verisi şeması — görsel roman + bulmaca (yazar ajanlar ve motor ajanı için kesin sözleşme)

Her bölüm için bir dosya: `dizi/<dil>/oyun_b<N>.json` (N = 1..6; `<dil>` = `tr` ya da `en`, iki dilde dosya adları, anahtarlar, id'ler ve sıralar birebir aynıdır). Geçerli JSON, tek nesne:

```json
{
  "no": 1,
  "ad": "Sis Kıyısı",
  "kitap": ["0", "1.1"],
  "ozet": "Bölüm seçme ekranında görünen 1–2 cümlelik özet (spoiler yok).",
  "baslangic": "b1-01",
  "sahneler": [
    {
      "id": "b1-01",
      "yer": "deniz-oda",
      "baslik": "Soğuk açılış · Gece 03:00",
      "kitapRef": "1.1",
      "satirlar": [
        {"k": "anlatici", "m": "Ekranda yanıp sönen imleç..."},
        {"k": "deniz", "m": "Neden iki kere çalıştırınca farklı sayı çıkıyor?", "d": "saskin"},
        {"k": "bayt", "m": "Çünkü...", "d": "sevinc", "bit": "11110000"}
      ],
      "kod": null,
      "secim": null,
      "bulmaca": null,
      "sonraki": "b1-02"
    }
  ],
  "akilda": ["Kapanışta gösterilecek 3–6 madde (bölümün ana fikirleri, kendi cümlelerinle)"],
  "fragman": "Sonraki bölüm fragmanı: 1–3 cümle."
}
```

## Alanlar
- `kitap` (bölüm) ve `kitapRef` (sahne/bulmaca): konu numaraları (ör. `"1.3"`, `"2.1–2.7"`). Arayüzde "Konu: 1.3" / "Topic: 1.3" olarak görünür; çevrilmez.
- `yer` (arka plan): `deniz-oda` | `ekran-ici` | `kiyi-feneri` | `sis` | `arsiv` | `liman` | `gumruk` | `tercume` | `dokumhane` | `rihtim` | `main-kapisi` | `bellek-sokagi` | `carsi` | `islemci`. Başka değer kullanma.
- `satirlar[].k` (konuşan): `anlatici` (sahne betimlemesi, italik gösterilir) | `arsivci` (belgesel dış ses) | `deniz` | `bayt` | `kazim` | `dilek` | `riza` | `saat` (konuşmaz: ses/ışık betimlemesi) | `kapi` | `sis` (konuşmaz: betimleme). 
- `satirlar[].d` (isteğe bağlı duygu): `notr` | `sevinc` | `saskin` | `kizgin` | `dusunceli` | `gergin`.
- `satirlar[].bit` (isteğe bağlı, yalnız `bayt` için): 8 karakterlik "0/1" dizisi; Bayt'ın lambalarının o anki hali. Duyguya ya da anlatılan sayıya uygun olsun.
- `satirlar[].m`: 1–3 cümle; `**kalın**` ve `` `kod` `` kullanılabilir. Bir satır uzun bir monolog olmasın; uzun anlatım birkaç satıra bölünür.
- `kod` (isteğe bağlı): sahnede ekranda gösterilecek C kodu ya da terminal çıktısı (string, `\n` ile). Derlenebilir/gerçek olmalı.
- `secim` (isteğe bağlı, hafif dallanma — hikâye yeniden birleşir): `{"soru": "...", "secenekler": [{"m": "Deniz'in söyleyeceği", "tepki": [satirlar], "git": "b1-04"}]}`. `git` yoksa `sonraki`'ye gider. Seçimler bilgi kaybettirmez; farklı soru sorma tadı verir (Deniz'in sorgulama biçimi: "neden?", "altında ne var?", "ya şöyle olsaydı?").
- `bulmaca` (isteğe bağlı; varsa sahne sonunda açılır ve çözülmeden `sonraki`'ye geçilmez):
  - Ortak: `{"tur": "...", "soru": "...", "ipucu": "tek cümle", "aciklama": "Çözülünce gösterilen 2–4 cümle NEDEN açıklaması (C standardına ve gcc davranışına sadık)", "basari": [satirlar], "kitapRef": "1.3"}`
  - `coktan`: `"secenekler": ["...", "...", "...", "..."], "dogru": 1, "yanlisTepki": {"0": [satirlar], "2": [satirlar]}` (yanlış seçeneği gerçek yanılgı; karakter suçlamadan düzeltir)
  - `bit`: `"baslangic": "00000000", "hedef": "01000001"` (oyuncu lambalara dokunarak hedefe ulaşır; soru hedefi sayı/karakter olarak söyler, ikilik deseni söylemez)
  - `sirala`: `"ogeler": ["doğru sırada", "..."]` (3–6)
  - `bosluk`: `"kod": "… ___ …", "kabul": [["int"], [";"]]` (büyük-küçük harf duyarlı)
  - `hata`: `"kod": "satırlar\n…", "hataSatiri": 3, "secenekler": ["neden 1", "..."], "dogru": 0`
  - `eslestir`: `"ciftler": [["sol", "sağ"], ...]` (3–5)
  - `cikti`: `"kod": "...", "secenekler": ["...", "..."], "dogru": 2`
- Bölüm başına 4–6 bulmaca, en az 3 farklı türde; her bölümde en az bir `bit` ya da `cikti` bulmacası.
- `sonraki: null` yalnız son sahnede (kapanışa geçer).
- Her sahnenin `id`'si bölüm içinde eşsiz; `git`/`sonraki`/`baslangic` var olan id'leri göstermeli; tüm sahnelere başlangıçtan ulaşılabilmeli.

## Doğrulama
`python3 dizi/motor/derle.py --dil tr --yalniz-dogrula` (ya da `--dil en`; `--gcc` ile kodlar da derlenir) şunları denetler: JSON geçerli; zorunlu alanlar; yer/k/d değerleri listede; bit dizileri 8 haneli 0/1; bulmaca türüne göre alanlar; tüm referanslar var; erişilebilirlik; kodlar gcc ile derleniyor (parçalar bir main içine konunca).
