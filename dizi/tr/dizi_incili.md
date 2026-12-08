# C: Makinenin Dili — Sezon 1 · Dizi İncili (tüm ajanların ortak kaynağı)

## Amaç
Dizi, C'nin ilk konularını (derleme, program yapısı, değişkenler ve bellek, veri türleri) bilgisayarın içinde geçen bir hikâyeyle anlatır: yazılan kodun makinede nereye gittiğini, neye dönüştüğünü ve neden öyle davrandığını görünür kılar. Ton: belgesel-drama + gizem + komedi-dram + bilim kurgu. Oyun: görsel roman + bulmaca.

## Kesin kurallar
1. **C standardı ve gcc'nin gerçek davranışı tek doğru kaynaktır.** Her bölüm, eşleştiği konuların TÜM ana fikirlerini sahnelerde öğretmeli. Standartla ve gcc'nin gerçekte yaptığıyla çelişme. Bölümün konularının ötesindeki makine ayrıntıları (gerçek bit desenleri, gcc çıktıları, x86-64/ARM) doğru olmak şartıyla gösterilebilir; "ileriki bir konu" diye işaretlenir.
2. **Hikâye süsler, bilgiyi bükmez.** Her benzetme sahne sonunda gerçek terime bağlanır (Bayt ya da Deniz "Yani: …" der).
3. **Gerçek kişiler:** Dennis Ritchie, Ken Thompson, Bell Laboratuvarları, UNIX, PDP-7/PDP-11, B dili, ANSI/ISO standartları — yalnız ARŞİVCİ'nin anlatımıyla, doğrulanabilir tarihî bilgi olarak. Onlara uydurma söz/diyalog YAZMA, iç dünyalarını uydurma, sahnede karakter olarak konuşturma. Tarih bilgisini kullanmadan önce emin değilsen web araması yapma imkânın yoksa genel kabul gören bilgiyle sınırlı kal (ör. C 1972 civarı Bell Labs'te UNIX için geliştirildi; B dilinden türedi; UNIX 1973'te büyük ölçüde C ile yeniden yazıldı; 1978 K&R kitabı; 1989 ANSI C / C89, 1990 ISO; C99, C11, C17, C23). Bu genel kabul görmüş bilgiyle çelişme ("1972'de Dennis Ritchie'nin Bell Laboratuvarları'nda UNIX'i yazmak için geliştirdiği").
4. **Ton:** sıcak, esprili, merak uyandıran; gerilim dozunda (korku değil, gizem). Profil B9 ton yasakları: "kolay", "basit", "sadece", "herkes bilir", "Yanlış!", "Maalesef", ünlem yağmuru yok. Türkçe, "sen" dili. Terimlerin İngilizcesi ilk geçişte parantezde.
5. **Kod:** Sahnelerde geçen her kod derlenebilir olmalı (`gcc -std=c17 -Wall -Wextra`; gcc çalışma alanında var). Bölüm 1–4 dışı sözdizimi YOK: `if`, döngü, dizi, işaretçi, `/` ve `%` operatörü, scanf yok; printf yalnız `%d`, `%c`, `%zu`, `\n`. Gerçek derleyici çıktısı gösteriyorsan gerçekten üret. Bit desenlerini python ile doğrula.
6. **Bölüm iskeleti:** Soğuk açılış (olay) → Jenerik notu → ARŞİV (belgesel parça, 1–3 sahne) → Perde 1–3 → her bölümde 4–6 [BULMACA] → Kapanış: "Akılda tut" (o konuların ana maddeleri, kendi cümleleriyle) → Sonraki bölüm fragmanı.
7. **Uzunluk:** Senaryo metni bölüm başına ~2500–4000 kelime. Oyun JSON'u senaryoyla aynı olay örgüsünü taşır ama daha sıkı: 12–22 sahne, sahne başına 4–14 diyalog satırı.

## Karakterler (doc'taki tabloyla aynı)
- **Deniz** — sen; ilk C programını yazarken ekranın içine çekilir. Sorgulayıcı: hep "neden?", "altında ne var?" diye sorar. Oyuncu karakteri.
- **Bayt** — 8 küçük lambadan oluşan avuç içi kadar bir varlık (1 bayt = 8 bit). Lambalarını yakıp söndürerek duygusunu gösterir (ör. sevinçte 11111111, utançta 00000001). Esprili, biraz ukala, çok sadık. E.T. gibi yol arkadaşı. Bellek Sokağı'ndan gelir; 3. bölümde evine döner.
- **Kâzım** — Limandaki gümrük memuru = önişlemci. Paketleri (#include) açıp içini olduğu gibi kopyalar, etiketleri (#define) değiştirir, notları (yorumları) çöpe atar. Hafif bürokrat mizahı.
- **Dilek** — Usta tercüman = derleyici. C'yi assembly'ye çevirir; dilbilgisine çok katı; tek `;` eksikse durur. Uyarı notları yazar ("bu yük şüpheli").
- **Rıza** — Rıhtım işçisi = bağlayıcı (linker). Parçaları kütüphanedeki hazır parçalarla (printf) birleştirir; bulamazsa "undefined reference" der.
- **Saat** — Hiç konuşmayan dev = işlemci (CPU). Yalnız komut alır; saniyede milyarlarca adım. Diyalogları yalnız ses/ışık betimlemesi.
- **Kapı Görevlisi** — İşletim sistemi. Programı başlatır, `main`'i çağırır, çıkışta durum kodunu teslim alır (0 = başarı).
- **Arşivci** — Dış ses, siyah-beyaz arşiv görüntüleri üzerinden gerçek tarihi anlatır (belgesel).
- **Sis** — Kıyı Feneri'nin ötesi = tanımsız davranış (UB). Sezonun gizemi. Konuşmaz; içine giren şey bazen sağlam çıkar, bazen çıkmaz.

## Dünya: Makine Diyarı
Kıyı Feneri (standardın sınırı, ötesinde Sis) · Derleyici Limanı (dört istasyon: gümrük/önişleme → tercüme odası/derleme → dökümhane/birleştirme → rıhtım/bağlama) · Main Kapısı · Bellek Sokağı (numaralı kutucuklar, 1 bayt, adres) · Türler Çarşısı (her dükkân bir tür; dükkânın gözlüğü bitlerin nasıl okunacağı).

## Sezonun gizemi
Programlar sırra kadem basıyor: biri bir gün doğru, ertesi gün yanlış sonuç veriyor, biri çöküyor. Deniz her bölümde bir vakayı çözer; her çözüm Sis'i işaret eder. Final: Sis bir kötü karakter değil, C'nin kurallarının hiçbir şey söylemediği yer; C seni korumaz, kuralları bilen oraya girmez. Sezon sonu: Deniz `return 0;` ile eve döner — ama ekranda yeni bir dosya açık: bir sonraki sezonun fragmanı (Sezon 2: operatörler, koşullar, döngüler).

## Bölümler
| No | Ad | Vaka | Konular |
|---|---|---|---|
| 1 (Pilot) | Sis Kıyısı | İki kez çalışınca iki farklı sonuç veren program; Deniz ekranın içine çekilir, Bayt'la tanışır; Arşiv: 1969–1973 Bell Labs, UNIX, B'den C'ye; C neden özel (düşük seviye, hızlı, küçük, seni korumaz) | Giriş (UB, C99/C11/C17/C23, kalıp satırları), 1.1 |
| 2 | Dört İstasyon | Deniz'in mektubu (merhaba.c) limanda kayboluyor; dört istasyonda iz sürüyor; derlenen vs yorumlanan (çevirmen benzetmesi), hata mesajından istasyon bulma, uyarı notları ve -Wall -Wextra | 1.2, 1.3, 1.4 |
| 3 | Kapıdaki Yabancı | Main Kapısı'nda "main benim" diyen iki kişi; Main yazan sahtekâr; return 0 ve Kapı Görevlisi'ne bırakılan durum kodu (0 başarı, EXIT_SUCCESS/FAILURE); başlık dosyaları = tanıtım kartları (< > vs " "); önişlemci satırına ; konmaz; deyim, blok, girinti yalnız insan için; yorumlar (// C99, /* */ iç içe olmaz); büyük-küçük harf | 2.1–2.7 |
| 4 | Numaralı Sokak | Bayt evine döner; boş sanılan evde önceki kiracının eşyaları (çöp değer); 1 bayt = 8 bit, 256 durum; int = 4 ev, adres = ilk ev; bildirim/atama/ilklendirme; = ile ==; lvalue (5 = x); global/static 0; adlandırma kuralları ve ayrılmış adlar | 3.1–3.4 |
| 5 | Aynı Bitler, Farklı Gözler | Türler Çarşısı'nda sayacı sıfıra dönen dükkân (unsigned sarılma) ve INT_MAX'ten bir adım ötede Sis'e düşen sayı (işaretli taşma UB); en az boyut, long'un sisteme göre değişmesi, signed/unsigned, char'ın işareti, limits.h, stdint (int32_t, uint8_t), size_t | 4 giriş, 4.1, 4.2, 4.3, 4.4 |
| 6 (Final) | Kayan Virgül | Hesaptan kaybolan kuruşlar (0.1+0.2, float/double, == yasağı, para kuruşla tamsayı); char kimlik kartları (ASCII, 'A'+1, '7'-'0', "A" iki bayt, UTF-8); kaçış dizileri (tek karakter, \0); sizeof tartısı (derleme zamanı, size_t, %zu); void'in üç yeri; Sis'in sırrı; eve dönüş return 0 | 4.5–4.9 |

## Bulmaca fikirleri (oyunda sahne ilerlemesini kilitleyen)
Bit lambaları (Bayt'ın lambalarını hedef sayıya yak), hata mesajından istasyon seçme, aşamaları sıraya dizme, kodda hatalı satırı bulma, boşluk doldurma, kimin konuştuğunu (hangi aşama) eşleştirme, çıktı tahmini, seçmeli sorgu (dedektif sorgusu: tanığa doğru soruyu sor).
