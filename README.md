**Türkçe** · [English](README.en.md)

# C: Makinenin Dili — Sezon 1

C programlamayı bilgisayarın içinde geçen altı bölümlük bir dizi olarak anlatan görsel roman + bulmaca oyunu. Telefonda, iPad'de ve masaüstü tarayıcıda çalışır; Türkçe ve İngilizce oynanabilir.

Deniz, gece üçte iki kez çalıştırdığı programın iki farklı sayı söylemesine şaşırır ve ekranın içine çekilir. Sekiz lambalı bir varlık olan Bayt'la birlikte Makine Diyarı'nda dolaşır: yazdığı kodun nereye gittiğini, neye dönüştüğünü ve neden öyle davrandığını görür. Her bölümde bir vaka çözülür; her çözüm Sis'i, yani C'nin kurallarının hiçbir şey söylemediği yeri işaret eder.

<p>
<img src="ekran-goruntuleri/sezon-tr.png" width="240" alt="Sezon ekranı (Türkçe)">
<img src="ekran-goruntuleri/dizi-sahne.png" width="240" alt="Bir sahne: Bayt ve kod paneli">
</p>

## Bölümler

| No | Ad | Konular |
|---|---|---|
| 1 | Sis Kıyısı | Tanımsız davranış (UB), C standardının sürümleri (C99, C11, C17, C23), sözdizimi kalıpları, C'nin neden özel olduğu |
| 2 | Dört İstasyon | Derlenen ve yorumlanan diller; önişleme → derleme → birleştirme → bağlama; hata ve uyarı mesajları, `-Wall -Wextra` |
| 3 | Kapıdaki Yabancı | `main`, `return 0` ve durum kodu; başlık dosyaları ve `#include`; önişlemci yönergeleri; deyimler, bloklar, yorumlar; büyük-küçük harf |
| 4 | Numaralı Sokak | Bellek, bayt ve adres; bildirim, atama, ilklendirme; çöp değer; adlandırma kuralları |
| 5 | Aynı Bitler, Farklı Gözler | Tam sayı türleri, `signed`/`unsigned`, taşma ve sarılma, `<limits.h>`, `<stdint.h>`, `size_t` |
| 6 | Kayan Virgül | `float`/`double`, `char` ve ASCII, kaçış dizileri, `sizeof`, `void` |

Bulmaca türleri: bit lambaları, çoktan seçmeli, sıralama, boşluk doldurma, hatayı bulma, eşleştirme ve çıktı tahmini. Çözülen her bulmacanın "Neden?" açıklaması oyun içi not defterinde birikir.

## Oynamak

Derlenmiş oyun `docs/` klasöründedir ve GitHub Pages ile doğrudan yayınlanabilir:

- Türkçe: `docs/index.html` → `https://<kullanıcı-adın>.github.io/<depo-adı>/`
- İngilizce: `docs/en/index.html` → `https://<kullanıcı-adın>.github.io/<depo-adı>/en/`

Sezon ekranındaki **TR | EN** anahtarı iki dil arasında geçer. İki dilin ilerlemesi ayrı tutulur (tarayıcıda localStorage); Ayarlar'dan yedek indirip geri yükleyebilirsin.

GitHub Pages için: **Settings → Pages → Build and deployment → Deploy from a branch**, dal `main`, klasör `/docs`.

## Derleme

Gereken tek şey Python 3 (ek paket yok).

```sh
python3 derle.py          # docs/index.html ve docs/en/index.html üretir
python3 derle.py --gcc    # oyundaki C kodlarını ayrıca gcc ile de derler
python3 -m http.server -d docs 8000
# tarayıcıda: http://localhost:8000  (İngilizce: http://localhost:8000/en/)
```

Tek bir dili derlemek ya da yalnız doğrulamak için:

```sh
python3 dizi/motor/derle.py --dil tr --yalniz-dogrula
python3 dizi/motor/derle.py --dil en -o /tmp/oyun-en.html
```

Betik şemayı denetler (alanlar, sahne bağlantıları, bulmaca yapısı, ton) ve hataları listeler.

## Klasörler

```
dizi/
  tr/                   Türkçe veri
    dizi_incili.md      karakterler, dünya, yazım kuralları
    senaryo_b1–b6.md    bölüm senaryoları (tam metin)
    oyun_b1–b6.json     oyun verisi (şema: belgeler/oyun_semasi.md)
  en/                   İngilizce veri (aynı dosya adları ve yapı)
  motor/
    sablon.html         görsel roman motoru, Türkçe arayüz
    sablon.en.html      aynı motor, İngilizce arayüz
    derle.py            doğrulama + derleme (--dil tr|en)
    ornek_bolum.json    motor denemesi için küçük örnek bölüm
belgeler/
  oyun_semasi.md        oyun verisi şeması
  ceviri_rehberi.md     Türkçe → İngilizce çeviri rehberi ve sözlük
ekran-goruntuleri/      README görselleri
docs/                   derlenmiş oyun (index.html, en/index.html)
derle.py                iki dili birden derler
```

## Bölüm eklemek ya da çevirmek

1. `belgeler/oyun_semasi.md` şemasına göre `dizi/tr/oyun_b<N>.json` dosyasını yaz (sahneler, konuşan karakterler, bulmacalar).
2. Çeviri için aynı dosyayı `dizi/en/` altına aynı adla, aynı anahtarlar ve id'lerle koy; yalnız okunan metinleri çevir (`belgeler/ceviri_rehberi.md`).
3. `python3 dizi/motor/derle.py --dil <tr|en> --yalniz-dogrula --gcc` ile denetle, sonra `python3 derle.py` ile `docs/`'u yeniden üret.

Arayüz metinleri `dizi/motor/sablon.html` (Türkçe) ve `dizi/motor/sablon.en.html` (İngilizce) içindedir; motorda yapılan bir değişiklik iki şablona da uygulanmalıdır.

## Notlar

- Gösterilen derleyici çıktıları x86-64 Linux üzerinde gcc 13 ile gerçekten üretildi. Apple Silicon Mac'te clang farklı sözcüklerle mesaj verir ve assembly ARM64 komutlarıyla görünür; aşamalar aynıdır.

## Lisans

Tüm hakları saklıdır. Ayrıntılar için [LICENSE](LICENSE) dosyasına bakın.
