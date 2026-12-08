## Bölüm 5 · Aynı Bitler, Farklı Gözler

*Türler Çarşısı'nda aynı dört bayt iki dükkânda iki ayrı sayıya dönüşür, bir sayaç sıfıra sarılır ve bir banka bakiyesi Sis'e düşer; Deniz, kutuya ne kadar yer ayrıldığını ve içindeki bitlerin nasıl okunacağını türün belirlediğini keşfeder.*

**Konular:** Veri türlerine giriş · 4.1 Tam sayı türleri · 4.2 `signed` ve `unsigned` · 4.3 Taşma (overflow) · 4.4 Boyutu kesin türler: `<stdint.h>`

---

### Sahne 1 · TÜRLER ÇARŞISI — DIŞ · gün batımı (Soğuk açılış)

Bellek Sokağı'nın sonunda zemin değişir. Numaralı kutucuklar bitmez ama üstlerine tenteler gerilmiştir: çarşı, aynı sokağın üstüne kurulmuştur. Her dükkânın kapısında bir tabela, her tezgâhta bir gözlük durur. Havada bakır ve ozon kokusu.

Çarşının ortasında, dört kutucuk genişliğinde tahta bir sandık. Üstünde 32 küçük lamba yanıp söner. İki dükkânın sahipleri sandığın iki yanında durmuş, kalabalığa tabelalarını gösteriyor.

Sol dükkânın tabelası: **INT**. Gözlükten okunan değer bir tahtaya tebeşirle yazılmış: `1078530011`.

Sağ dükkânın tabelası: **FLOAT**. Onun tahtasında: `3.14159274…`

Kalabalık uğulduyor. Biri "Sandık birinin, değer birinin" diye bağırıyor; kimse kimseyi dinlemiyor.

Deniz ve Bayt köşeden çıkar. Bayt'ın lambaları merakla yanar: `10101010`.

**DENİZ:** Bir dakika. İkisi de aynı sandığa bakıyor. Nasıl iki farklı sayı okuyorlar?

**BAYT:** Hoş geldin Türler Çarşısı'na. Burada kavga hep aynı: bitler aynı, gözlük farklı.

Deniz sandığa yaklaşır. Lambaları tek tek okur, Bayt yanında sayar.

```
01000000 01001001 00001111 11011011
```

**DENİZ:** Otuz iki lamba. Dört bayt. Bellek Sokağı'ndaki dört ev, yani bir `int`'in kapladığı yer.

**BAYT:** Ya da bir `float`'ın. O da dört bayt.

Uzaktan bir çan sesi. Çarşının duvarına iki yeni ilan yapıştırılıyor. Rüzgâr kâğıtları dalgalandırır.

> **KAYIP İLANI:** Kilometre sayacı dükkânının sayacı gece 999999'dan 000000'a döndü. Arayan yok, soran yok.
>
> **KAYIP İLANI:** Banka dükkânında bir müşterinin bakiyesi yatırılan paradan sonra kayboldu. Son görüldüğü yer: Kıyı Feneri'nin ötesi.

Deniz ikinci ilana bakar. "Kıyı Feneri'nin ötesi." Pilottan beri tanıdığı o kelime: Sis.

**DENİZ (fısıltıyla):** Yine o.

**BAYT** (lambaları kısılır, `00011000`)**:** Yine o.

---

### Jenerik notu

*Siyah ekranda tek bir bit yanar, sönmez. Yanına bir tane daha, sonra bir tane daha; sekiz olunca bir bayt, dört bayt olunca bir sandık. Sandığın üstüne iki farklı gözlük düşer ve gözlüklerin camında iki ayrı sayı belirir. Başlık: **C: Makinenin Dili** · Bölüm 5 · **Aynı Bitler, Farklı Gözler**.*

---

### Sahne 2 · ARŞİV — İÇ · siyah-beyaz (Makineler aynı boyda değildi)

Arşiv görüntüleri: buzdolabı boyunda dolaplar, delikli kâğıt şeritler, ışıklı paneller. Görüntü hafifçe titrer.

**ARŞİVCİ (dış ses):** 1960'ların sonunda Bell Laboratuvarları'nda UNIX'in ilk sürümü bir PDP-7 üzerinde çalışıyordu. Bu makinenin bellek sözcüğü 18 bitti.

Görüntü değişir: daha küçük, daha düzenli bir panel.

**ARŞİVCİ (dış ses):** Ardından PDP-11 geldi: 16 bitlik bir makine, belleği 8 bitlik baytlarla adresleniyordu. C bu makine üzerinde olgunlaştı ve ilk C derleyicilerinde `int` 16 bitti.

Bir harita belirir; üzerinde farklı şirketlerin farklı makineleri, oklarla birbirine bağlı.

**ARŞİVCİ (dış ses):** C kısa sürede başka makinelere taşındı. Her makinenin kendi doğal boyu vardı. 1989'da ANSI C standardı yayımlandığında, standart türlerin kesin boyutunu değil, **en az** boyutunu yazdı: `int` en az 16 bit, `long` en az 32 bit. Türlerin sınırlarını öğrenmek için `<limits.h>` başlığı da standardın parçasıydı.

Arşiv görüntüsü bir takvim yaprağına geçer: 1999.

**ARŞİVCİ (dış ses):** On yıl sonra C99 standardı geldi. Ağ protokolleri ve dosya biçimleri gibi "tam 32 bit" isteyen işler için `<stdint.h>` başlığı ve `int32_t` gibi boyutu kesin türler eklendi. `long long` da bu standartla resmî olarak dile girdi.

Görüntü renklenir, çarşıya döner.

**DENİZ:** Yani standart "en az" diyor, çünkü C'nin yazıldığı günlerde makineler aynı boyda değildi.

**BAYT:** Her makineye "benim ölçüm bu" diyemezsin. "Şundan küçük olmasın" dersin. Gerisini makine seçer.

---

### Sahne 3 · TÜRLER ÇARŞISI · GÖZLÜKÇÜ DÜKKÂNI — İÇ · akşam (Perde 1: Tür neyi belirler?)

Dar, uzun bir dükkân. Duvarlarda yüzlerce gözlük; her birinin sapında bir tür adı kazılı: `char`, `short`, `int`, `long`, `float`, `double`. Tezgâhta, sandıktan alınmış dört bayt bir kumaşın üstünde duruyor.

Deniz bir gözlüğü alır, sapında `int` yazıyor. Takar. Dört baytın üstünde rakamlar yüzmeye başlar: `1078530011`.

Gözlüğü çıkarır, `float` yazanı takar. Rakamlar kayar, bir virgül belirir: `3.14159274…`

**DENİZ:** Bitler yerinden kıpırdamadı. Değişen tek şey benim gözlüğüm.

**BAYT:** Türün iki işi var. Birincisi: kutu kaç bayt yer kaplayacak? İkincisi: içindeki 0 ve 1'ler nasıl okunacak?

**DENİZ:** `int` gözlüğü bu 32 biti düz bir ikilik sayı gibi okuyor. `float` gözlüğü ise… farklı bir harita kullanıyor.

**BAYT:** `float` gözlüğü bitleri üç gruba ayırıyor: bir işaret biti, sayının büyüklüğünü söyleyen bir üs ve basamakları tutan bir kesir. O haritayı bir sonraki bölümde, kayan virgülün kendi dükkânında göreceksin.

Deniz, dört baytın yanına not düşer:

```
bitler:          01000000 01001001 00001111 11011011
int gözlüğüyle:  1078530011
float gözlüğüyle: 3.14159274...  (π'ye çok yakın)
```

*(Makine ayrıntısı, ileriki bir konu: Bu iki okuma gerçektir; bit deseni python ile doğrulandı. Aynı baytları C'de iki gözlükle okutmak için işaretçiler gerekir; o kapı ileriki bir konuda açılıyor. Ayrıca x86-64 ve ARM makineleri bu dört baytı bellekte ters sırada, en düşük bayt önce gelecek şekilde saklar; burada rahat okunsun diye en anlamlı bayt solda yazıldı.)*

**DENİZ:** O zaman sandık kavgası saçma. İkisi de haklı.

**BAYT:** İkisi de kendi gözlüğüne göre haklı. Haksızlık, sandığa yanlış gözlükle bakıp "bu sayı benim" demekte başlıyor.

**DENİZ:** Yani: tür, kutunun bellekte kaç bayt kapladığını ve içindeki bitlerin nasıl yorumlanacağını belirler. Aynı 4 bayt `int` olarak bir tamsayı, `float` olarak bambaşka bir ondalıklı sayıdır.

> **[BULMACA · çoktan seçmeli]** İki dükkân aynı dört bayttan neden iki farklı değer okudu?
> A) Sandık taşınırken bazı bitler değişti.
> B) `float` dükkânı bitleri yanlış saydı.
> C) Bitler aynı; tür, o bitlerin nasıl yorumlanacağını belirler.
> D) `int` 4 bayt, `float` 8 bayt olduğu için.
> **Çözüm:** C. Bitler yerinden oynamadı. `int` ve `float` ikisi de tipik olarak 4 bayttır (D bu yüzden tutmaz); fark, aynı desenin hangi kurala göre okunduğudur.

---

### Sahne 4 · TÜRLER ÇARŞISI · ÖLÇÜLER SIRASI — DIŞ · akşam (Perde 1: Kaç oda?)

Çarşının ana caddesi. Dükkânlar boylarına göre sıralanmış: en baştaki tek odalı küçücük bir kulübe, sonra iki odalı, sonra dört odalı, sonra sekiz odalı. Her dükkânın kapısında bir pirinç levha.

| Dükkân | Kapıdaki levha |
|---|---|
| `char` | 1 oda · karakterler, ham baytlar |
| `short` | 2 oda · -32.768 – 32.767 |
| `int` | 4 oda · yaklaşık ±2,1 milyar · "Varsayılan tamsayı" |
| `long` | ??? |
| `long long` | 8 oda · yaklaşık ±9,2 × 10¹⁸ |

`long` dükkânının önünde Deniz durur. Levhada oda sayısı yerine iki ayrı plaka çakılı. Birinde **WINDOWS: 4 ODA**, ötekinde **LINUX / macOS: 8 ODA**.

**DENİZ:** Bu dükkân hangi şehirde açıldığına göre büyüyüp küçülüyor mu?

**BAYT:** Tam olarak öyle. 64 bitlik Linux'ta ve macOS'ta `long` 8 bayttır. 64 bitlik Windows'ta 4 bayt kalır. Standart ikisine de izin verir, çünkü tek şartı "en az 32 bit".

**DENİZ:** Benim Mac'imde 8. Ama arkadaşım Windows'ta aynı kodu derlerse 4.

**BAYT:** Ve sen "`long` büyük sayıları tutar" diye güvenip 3 milyarı koyarsan, Windows'ta kutu taşar. Bu yüzden `long` için "dikkatli kullan" denir.

Bayt bir tezgâhın üstüne çıkar, küçük bir terminal penceresi açar. Ekrana çarşının ölçü defterini yazdırır:

```c
#include <stdio.h>

int main(void)
{
    printf("%zu\n", sizeof(char));
    printf("%zu\n", sizeof(short));
    printf("%zu\n", sizeof(int));
    printf("%zu\n", sizeof(long));
    printf("%zu\n", sizeof(long long));
    return 0;
}
```

Bu çarşının makinesinde (64 bitlik Linux, gcc 13) gerçek çıktı:

```
1
2
4
8
8
```

**DENİZ:** `sizeof`'u görmüştüm. Bir sonraki bölümde onun tartısına çıkacağız, değil mi?

**BAYT:** Sabret. Şimdilik bil: "kaç bayt?" sorusunu ezberle değil, bu tartıyla cevaplıyoruz.

**DENİZ:** Tabloda yazan "tipik" değerler o zaman bugünkü 64 bitlik bilgisayarların değerleri.

**BAYT:** Evet. Standart yalnız tabanı çizer: `char` en az 8 bit, `short` ve `int` en az 16 bit, `long` en az 32 bit, `long long` en az 64 bit. Üstü makinenin tercihi.

**DENİZ:** Yani: C standardı türlerin kesin boyutunu değil, en az boyutunu belirler. Tamsayı için varsayılan seçim `int`; `long`'un boyutu sisteme göre değişir.

> **[BULMACA · eşleştir]** Dükkânları tipik 64 bitlik sistemdeki oda sayılarıyla eşleştir.
> `char` → 1 bayt · `short` → 2 bayt · `int` → 4 bayt · `long long` → 8 bayt · `long` → sisteme göre: Windows'ta 4, Linux/macOS'ta 8
> **Çözüm:** `long` tek başına bir sayıyla eşleşmez; doğru cevabı "sisteme göre" kartıdır.

---

### Sahne 5 · TÜRLER ÇARŞISI · KİLOMETRE SAYACI DÜKKÂNI — İÇ · gece (Perde 2: Sıfırın altı)

İlk kayıp ilanının dükkânı. İçeride eski bir arabanın göğüs paneli, ortasında altı haneli mekanik bir sayaç: `000000`. Dükkân sahibi sessizce tezgâhın arkasında oturuyor, sayaca bakıyor. Duvarda bir tabela: **İŞARETSİZ (UNSIGNED) · NEGATİF SAYI YOKTUR**.

**DENİZ:** Dün gece 999999'du. Bir kilometre daha gitti, şimdi 000000.

**BAYT:** Sayacın yedinci hanesi yok. Yer bitince başa sarar.

**DENİZ:** Peki bu bir hata mı?

**BAYT:** Hayır. Bu dükkânın kuralı bu. İşaretsiz (unsigned) türler yalnız 0 ve pozitif sayı tutar. Negatife harcanan yeri pozitif tarafa ekler: 4 baytlık bir `unsigned int` 0 ile yaklaşık 4,29 milyar arasını tutar.

**DENİZ:** Ve 0'dan 1 çıkarırsam?

**BAYT:** −1 diye bir oda yok. Sayaç geriye doğru sarılır: en büyük değere.

Bayt kendini tezgâha koyar. Sekiz lambası, küçük bir sayaç gibi dizilir.

**BAYT:** Bir bayt, `unsigned char` olarak düşün beni. Sekiz lambam var, 256 durumum var: 0'dan 255'e. Hadi, beni en büyük değerime yak.

> **[BULMACA · bit lambaları]** Bayt'ın lambalarını, bir `unsigned char`'ın tutabileceği en büyük değere getir.
> Başlangıç: `00000000` → Hedef: 255
> **Çözüm:** `11111111`. Sekiz lambanın hepsi yanık: 128+64+32+16+8+4+2+1 = 255.

Lambaların hepsi yanınca Bayt parlar, `11111111`. Sonra Deniz parmağıyla bir kez daha dokunur, "+1".

Sekiz lamba aynı anda söner: `00000000`.

**BAYT** (sesi titrer)**:** İşte. Kilometre sayacı. Dokuzuncu lambam yok.

Bayt terminale yazar:

```c
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    uint8_t sayac = 255;
    sayac = sayac + 1;
    printf("%d\n", sayac);

    unsigned char bos = 0;
    bos = bos - 1;
    printf("%d\n", bos);
    return 0;
}
```

Gerçek çıktı:

```
0
255
```

**DENİZ:** İkisi de her seferinde aynı mı çıkar?

**BAYT:** Her seferinde, her makinede. İşaretsiz türlerde taşma **tanımlıdır**: sonuç sarılır. Bu dükkân Sis'e hiç yaklaşmaz.

**DENİZ:** O zaman sayaç kaybolmadı. Kurala uydu. Vakanın ilk yarısı kapandı.

**DENİZ:** Yani: işaretsiz bir sayı 0'ın altına inemez; 0'dan 1 çıkarınca en büyük değere sarılır (wrap-around). Bu davranış tanımlıdır.

> **[BULMACA · çıktı tahmini]** Bu satırlar ne yazdırır?
> ```c
> unsigned char bos = 0;
> bos = bos - 1;
> printf("%d\n", bos);
> ```
> A) -1 · B) 0 · C) 255 · D) Tanımsız davranış
> **Çözüm:** C) 255. `unsigned char` −1'i tutamaz; 0'dan geriye sarılıp en büyük değeri, 255'i alır. İşaretsiz taşma tanımlı olduğu için D değil.

---

### Sahne 6 · TÜRLER ÇARŞISI · İKİ YÜZLÜ HAN — İÇ · gece (Perde 2: `char`'ın işareti)

Eski, taş bir han. Girişte bir aynalı kapı. Kapının iki yüzünde iki ayrı yazı: ön yüzde **İŞARETLİ**, arka yüzde **İŞARETSİZ**. Kapı rüzgârda döner durur.

Deniz içeri bakar. Kapının hangi yüzünün sokağa baktığı, hangi makinenin sokağında durduğuna göre değişiyor.

**DENİZ:** `char` dükkânı neden kapısını karar veremeyen biri gibi döndürüyor?

**BAYT:** Çünkü standart ona kesin bir yüz vermemiş. `char` işaretli mi işaretsiz mi, sisteme bağlı. `int`, `short`, `long` varsayılan olarak işaretlidir; `char` öyle bir garanti taşımaz.

Bayt terminale bir deneme yazar:

```c
#include <stdio.h>

int main(void)
{
    char c = 200;
    unsigned char u = 200;
    printf("%d\n", c);
    printf("%d\n", u);
    return 0;
}
```

Bu makinede (x86-64 Linux) gerçek çıktı:

```
-56
200
```

Sonra Bayt aynı kodu bir bayrakla, `char`'ı işaretsiz sayan bir makineyi taklit ederek derler: `gcc -std=c17 -Wall -Wextra -funsigned-char`. Çıktı:

```
200
200
```

**DENİZ:** Aynı kod, aynı 200. Bir makinede −56, ötekinde 200. Ve derleyici `-Wall -Wextra` ile bile bir şey demedi.

**BAYT:** x86-64 makinelerde ve Apple'ın Mac'lerinde `char` genelde işaretlidir. ARM işlemcili Linux makinelerde ise genelde işaretsizdir. Hangisi olduğunu kodun bilmez.

**DENİZ:** O zaman ham bayt, mesela bir dosyadan okunan bir bayt ya da bir pikselin rengi işliyorsam…

**BAYT:** …kapıyı sen sabitlersin: açıkça `unsigned char` yazarsın. Böylece 0–255 arası her yerde aynı kalır.

**DENİZ:** Yani: `char`'ın işaretli mi işaretsiz mi olduğu sisteme göre değişir. Ham bayt işlerken açıkça `unsigned char` yaz.

---

### Sahne 7 · TÜRLER ÇARŞISI · BANKA DÜKKÂNI — İÇ · gece yarısı (Perde 3: Sis'e düşen sayı)

İkinci ilanın dükkânı. Mermer bir tezgâh, arkasında dört kutucuk genişliğinde bir kasa. Kasanın kapağında kazınmış: **`int` · İŞARETLİ**. Kasanın camından görülen bakiye: `2147483647`.

Kasanın arka duvarı yok. Arka taraf doğrudan sisli bir boşluğa açılıyor. Sisin içinden, çok uzakta, Kıyı Feneri'nin ışığı dönüyor.

**DENİZ:** Bu kasa ağzına kadar dolu.

**BAYT:** `INT_MAX`. 4 baytlık bir `int`'in tutabildiği en büyük sayı: 2.147.483.647.

Deniz tezgâhtaki fişi okur: "Yatırılan: 1." Fiş kasaya girer. Kasanın camındaki rakamlar bir an titrer. Sonra sis kasanın içine dolar. Rakamlar bulanıklaşır.

Kapıdan biri girer: Dilek. Liman'daki usta tercüman. Elinde kalın bir defter, gözlüğünün ucundan bakıyor.

**DİLEK:** Beni çağırdınız mı, yoksa sis mi çağırdı?

**DENİZ:** Dilek. Sen derleyicisin. Bu kasa neden Sis'e açılıyor?

**DİLEK:** Çünkü işaretli (signed) bir türde taşma tanımsız davranıştır. Standart, `INT_MAX`'e 1 eklenince ne olacağı hakkında tek kelime söylemez. Söylemediği yer Sis'tir.

**DENİZ:** Ama sayacın dükkânında sarılıyordu. Burada da negatife döner, en küçük sayıya, öyle değil mi?

**DİLEK** (defterini açar)**:** "Negatife döner" diye düşünme. Ben öyle düşünmüyorum. Ben şunu düşünüyorum: bu programın yazarı kurallara uyuyor; demek ki taşma hiç olmayacak. Ve kodu buna göre düzenliyorum.

Dilek defterden bir sayfa koparır, terminale yapıştırır:

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    int x = INT_MAX;
    int y = x + 1;
    printf("%d\n", y);
    printf("%d\n", y > x);
    printf("%d\n", x + 1 > x);
    return 0;
}
```

*(`>` karşılaştırma operatörü ileriki bir konu, `==` ile aynı ailede gelecek: doğruysa `1`, değilse `0` verir. Burada yalnız Sis'i göstermek için ödünç alındı.)*

`gcc -std=c17 -Wall -Wextra` ile, bu makinede gerçek çıktı (hem `-O0` hem `-O2`):

```
-2147483648
0
1
```

Deniz satırları tek tek okur. Bayt'ın lambaları karmakarışık yanıp söner: `01101001`, `10010110`.

**DENİZ:** Dur. İkinci satır diyor ki `y`, `x`'ten büyük değil: 0. Üçüncü satır diyor ki `x + 1`, `x`'ten büyük: 1. Aynı hesap, aynı programda, iki ayrı cevap.

**DİLEK:** Üçüncü satıra baktığımda hesap yapmadım. "Bir sayıya 1 eklenirse büyür; taşma olmaz; o hâlde sonuç her zaman 1" dedim ve oraya 1 yazdım. İkinci satırda ise elimde hazır bir `y` vardı; makine onu okudu.

**DENİZ:** Yani −2147483648'i görüp "sarıldı" sanırsam, bu makinenin bu seferki halini görmüş olurum. Kuralı değil.

**DİLEK:** Kural yok. O yüzden Sis.

Bayt tezgâhın kenarından bir dedektör çıkarır: `-fsanitize=undefined`. Aynı kod onunla derlenir. Ekrana kırmızı bir satır düşer:

```
of2.c:7:9: runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'
```

**BAYT:** Sis dedektörü. "2147483647 + 1, `int` türünde temsil edilemez" diyor. Derleyiciyle gelen bu araç, programı çalışırken izler ve tanımsız davranışa girdiği anı yakalar. (İleriki bir konu, araç kutusunda.)

**DİLEK:** Bir şey daha. Sabitlerle yazarsan ben de seni uyarırım:

```
w.c:6:21: warning: integer overflow in expression of type 'int' results in '-2147483648' [-Woverflow]
    6 |     int z = INT_MAX + 1;
      |                     ^
```

**DİLEK:** Bu notta "−2147483648 olur" yazması seni kandırmasın. Bu, benim bu makinede bu sabite yaptığım şey. Uyarı notu "bu yük şüpheli" demektir. Uyarıyı hata gibi ciddiye al: birçok UB uyarı olarak başlar.

**DENİZ:** Kayıp bakiye kaybolmadı. Hiç var olamayacağı bir yere yürüdü.

**DENİZ:** Yani: işaretli türlerde taşma UB'dir. "Negatife döner" diye düşünme; derleyici taşmanın hiç olmayacağını varsayar ve kodu buna göre değiştirebilir. İşaretsiz türlerde ise taşma tanımlıdır, sarılır.

> **[BULMACA · çıktı tahmini]** Bu satırlar ne yazdırır?
> ```c
> int x = INT_MAX;
> x = x + 1;
> printf("%d\n", x);
> ```
> A) -2147483648 · B) 0 · C) 2147483648 · D) Tanımsız davranış: tahmin edilemez
> **Çözüm:** D. İşaretli taşma UB'dir. Bu makinede bir kez −2147483648 görmen, bir sonraki derlemede ya da başka bir makinede aynısını göreceğinin garantisi değildir. C) ise `int`'e hiç sığmaz.

---

### Sahne 8 · TÜRLER ÇARŞISI · GÜMRÜK TEZGÂHI — İÇ · gece yarısı (Perde 3: Önceden ölç)

Banka dükkânının yanında küçük bir gümrük kulübesi. Kâzım, Liman'dan buraya şube açmış. Tezgâhında mühürler, kolilerin üstünde başlık dosyası etiketleri.

**KÂZIM:** Sınır meselesi mi? Sınır benim işim. Buyurun, `<limits.h>` kolisi. İçinde sınırların resmî listesi var.

Kâzım koliyi açar ve içindekileri olduğu gibi tezgâha döker: kartlar. Her kartta bir ad ve bir değer.

| Kart | Bu makinedeki değeri |
|---|---|
| `INT_MAX` | 2147483647 |
| `INT_MIN` | -2147483648 |
| `UCHAR_MAX` | 255 |

**KÂZIM:** `#include <limits.h>` yazarsınız, ben bu kartları kodunuza kopyalarım. Ezbere sayı yazmazsınız; makine hangi sınırı taşıyorsa kart onu söyler.

**DENİZ:** Peki bakiyeyi kurtarmak için ne yapmalıydı?

**BAYT:** İki yol var. Birincisi: sonuç sığmayabilecekse daha büyük bir tür seç. Bakiye `long long` kasasında olsaydı, sekiz odası vardı.

**DENİZ:** İkincisi?

**BAYT:** İşlemden **önce** kontrol et. Taştıktan sonra bakmak işe yaramaz; o an zaten Sis'tesin. Kasada ne kadar boş yer kaldığını önce ölç.

Bayt terminale yazar:

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    int bakiye = 2147483000;
    int yatan = 500;
    printf("%d\n", INT_MAX - bakiye);
    bakiye = bakiye + yatan;
    printf("%d\n", bakiye);
    return 0;
}
```

Gerçek çıktı:

```
647
2147483500
```

**DENİZ:** `INT_MAX - bakiye` kasada kalan boş yeri söylüyor: 647. Çıkarma yaptığım için kendisi taşmaz. 500 yatırınca sığıyor.

**BAYT:** Ve 700 yatırmak isteseydin, kalan yer 647 diye işlemi yapmazdın. "Yer varsa yatır, yoksa yatırma" kararını sezon 2'de, koşullar gelince koda dökeceğiz. Ama fikir bu: önce ölç, sonra topla.

**DENİZ:** Yani: taşmadan korunmak için ya daha büyük bir tür kullan ya da işlemden önce kontrol et. Sınırlar `<limits.h>` içindeki `INT_MAX`, `INT_MIN` gibi adlarla bilinir.

---

### Sahne 9 · TÜRLER ÇARŞISI · KESİN ÖLÇÜ ATÖLYESİ — İÇ · gece (Perde 3: `<stdint.h>`)

Çarşının en sessiz dükkânı. Burada hiçbir şeyin boyu şehre göre değişmiyor. Raflarda kalıplar: üzerlerinde `int8_t`, `int16_t`, `int32_t`, `int64_t`; yan rafta `uint8_t`, `uint16_t`, `uint32_t`, `uint64_t`. Kalıpların hepsi milimetrik.

**DENİZ:** Bu dükkânın levhaları "en az" demiyor.

**BAYT:** Burada "tam" yazıyor. `int32_t` her yerde tam 32 bit işaretli tamsayı. `uint8_t` tam 8 bit işaretsiz. Baştaki `u`, unsigned demek.

**DENİZ:** Neden ayrı bir dükkân? `int` zaten 4 bayt değil mi?

**BAYT:** Bugün senin makinende. Ama arşivi hatırla: bir zamanlar 2 bayttı ve standart hâlâ en az 16 bit diyor. Bir dosya biçimi "bu alan 4 bayttır" diyorsa, ya da ağdan gelen bir paket, ya da bir çamaşır makinesinin küçük işlemcisi… orada tahmine yer yok.

Bayt bir kalıbı alır, içine bir sayı döker:

```c
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    int32_t kasa = 2000000000;
    printf("%d\n", kasa);
    printf("%zu\n", sizeof(kasa));
    return 0;
}
```

Gerçek çıktı:

```
2000000000
4
```

Rafın en ucunda ayrı bir kalıp duruyor; üstünde `size_t` yazıyor. Gölgesi uzun.

**DENİZ:** Bu da bir boyut türü mü?

**BAYT:** Bellekteki boyutları ve dizi indekslerini tutan işaretsiz tür. `sizeof`'un sonucu bu türdendir. İşaretsiz, çünkü bir şeyin boyu negatif olamaz.

**DENİZ:** `%zu` onun için miydi?

**BAYT:** Aynen. Tartıya bir sonraki bölümde çıkıyoruz.

**DENİZ:** Yani: boyutun önemli olduğu yerlerde (dosya biçimleri, ağ, gömülü sistemler) `<stdint.h>`'teki `int32_t`, `uint8_t` gibi boyutu kesin türleri kullan. `size_t`, boyutları tutan işaretsiz türdür.

> **[BULMACA · boşluk doldur]** Bir dosya biçimi "bu alan tam 32 bitlik işaretli tamsayıdır" diyor. `INT_MAX` da kullanılacak. Boşluklara ne gelir?
> ```c
> #include <stdio.h>
> #include <___>
> #include <stdint.h>
>
> ___ kasa = 2000000000;
> printf("%d\n", kasa);
> ```
> **Çözüm:** `limits.h` ve `int32_t`. Sınırlar `<limits.h>`'te, boyutu kesin türler `<stdint.h>`'te durur.

---

### Sahne 10 · TÜRLER ÇARŞISI · MEYDAN — DIŞ · şafak (Kapanış)

Sandık hâlâ meydanda. İki dükkân sahibi yorgun, ama artık bağırmıyorlar. Deniz sandığın önüne iki tabela diker: biri **INT GÖZLÜĞÜYLE: 1078530011**, öbürü **FLOAT GÖZLÜĞÜYLE: 3.14159274…**. Altına üçüncü bir tabela: **BİTLER: AYNI**.

**DENİZ:** İki vaka, iki ayrı son. Sayaç kurala uydu ve sarıldı. Bakiye kuralın bittiği yere yürüdü.

**BAYT:** Ve kuralın bittiği yer…

**DENİZ:** …hep aynı yer. Pilotta iki farklı sayı veren program. Bellek Sokağı'nda önceki kiracının eşyaları. Şimdi taşan bakiye. Her vaka Sis'i gösteriyor.

Uzakta, Kıyı Feneri'nin ışığı sisin üstünde döner. Bir an, sisin içinde bir şekil belirir gibi olur, sonra kaybolur.

**BAYT** (lambaları yavaşça, `00111100`)**:** Bir şey daha var. Çarşının en uç köşesinde bir kuyumcu var. Terazisi hep bir toz kadar eksik tartıyor. Kuruşlar kayboluyor.

**DENİZ:** Kuyumcu mu?

**BAYT:** Kayan virgül kuyumcusu.

Deniz'in yüzünde aynı soru, sezonun başından beri taşıdığı: *Bunun altında ne var?*

Kararma.

---

### Akılda tut

- Tür iki şey söyler: kutu kaç bayt yer kaplar ve içindeki bitler nasıl okunur. Aynı 4 bayt `int` gözlüğüyle bir tamsayı, `float` gözlüğüyle bambaşka bir ondalıklı sayıdır.
- C standardı kesin boyut değil, **en az** boyut belirler. Tamsayı için varsayılan seçim `int`. `long` Windows'ta 4, Linux/macOS'ta 8 bayt; ona güvenmeden önce iki kez düşün.
- `unsigned` türler 0'ın altına inemez; taşınca kilometre sayacı gibi sarılır ve bu **tanımlıdır**.
- İşaretli taşma **UB**'dir. "Negatife döner" diye düşünme; derleyici taşmanın olmayacağını varsayar. Önceden kontrol et ya da daha büyük tür seç; sınırlar `<limits.h>`'te.
- `char`'ın işareti sisteme bağlıdır; ham baytta `unsigned char` yaz. Boyut önemliyse `<stdint.h>`: `int32_t`, `uint8_t`. Boyutlar için işaretsiz `size_t`.

### Sonraki bölümde

*Kuyumcunun terazisinde 0,1 ile 0,2 yan yana duruyor ve toplamları 0,3'ü bir türlü tutmuyor. Bir kimlik dairesinde her harf bir sayı taşıyor; "ş" ise kapıdan tek başına sığmıyor. Çarşının tartısı, program daha çalışmadan her şeyin ağırlığını biliyor. Ve Kıyı Feneri'nde, sezonun başından beri bekleyen soru sonunda cevabını buluyor: Sis nedir? Deniz eve dönebilecek mi?* **Sezon finali: Kayan Virgül.**
