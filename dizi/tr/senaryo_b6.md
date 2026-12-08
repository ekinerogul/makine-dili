## Bölüm 6 · Kayan Virgül (Sezon Finali)

*Çarşının kuyumcusunda kuruşlar kaybolur, kimlik dairesinde her harf bir sayı taşır, tartı program çalışmadan her şeyi bilir; Deniz sonunda Sis'in ne olduğunu öğrenir, pilottaki iki farklı sayının sırrını çözer ve `return 0;` ile eve döner.*

**Konular:** 4.5 Ondalıklı sayılar: `float` ve `double` · 4.6 `char` ve karakterler · 4.7 Kaçış dizileri · 4.8 `sizeof` operatörü · 4.9 `void`

---

### Sahne 1 · TÜRLER ÇARŞISI · KAYAN VİRGÜL KUYUMCUSU — İÇ · sabah (Soğuk açılış)

Çarşının en uç köşesi. Camekânlı, sıcak ışıklı bir dükkân. Tezgâhta pirinç bir terazi; kefelerinin kenarına küçük ekranlar takılmış. Duvarda bir tabela: **KAYAN VİRGÜL · ÇOK BÜYÜĞÜ DE TARTARIZ, ÇOK KÜÇÜĞÜ DE**.

Deniz ve Bayt içeri girer. Bayt'ın lambaları sabah ışığında soluk: `00100100`.

Terazinin sol kefesine 0,1 gramlık bir altın tozu konur. Ekranda: `0.1`. Yanına 0,2 gram. Ekranda: `0.2`. Sağ kefeye, kalibrasyon ağırlığı olarak 0,3 gramlık bir külçe.

Terazi dengeye gelmez. İbre, gözle zor görülecek kadar sola kayar ve titrer.

**DENİZ:** 0,1 artı 0,2. Bunu ilkokulda öğrendim. Neden dengede değil?

**BAYT:** Kuyumcu her sabah aynı şeyi deniyor. Her sabah aynı sonuç. Kuruşlar böyle kayboluyor.

Tezgâhın arkasındaki defterde, kırmızı mürekkeple:

```
0.1 + 0.2 = 0.30000000000000004
```

**DENİZ:** Sondaki 4 nereden çıktı?

**BAYT** (lambaları `01000000`)**:** Bu dükkânın sırrı. Ve sezonun son vakası.

---

### Jenerik notu

*Siyah ekranda bir virgül belirir. Sağa kayar, sola kayar; kaydıkça yanındaki rakamlar büyür, küçülür ama rakamların sayısı hiç artmaz. Virgülün arkasından ince bir sis yükselir. Başlık: **C: Makinenin Dili** · Bölüm 6 · Sezon Finali · **Kayan Virgül**.*

---

### Sahne 2 · ARŞİV — İÇ · siyah-beyaz (Ortak dil arayışı)

Arşiv görüntüleri: farklı markalardan delikli kart makineleri, teleks cihazları, yan yana dizilmiş terminaller.

**ARŞİVCİ (dış ses):** 1960'lardan önce her bilgisayar üreticisi harfleri kendi sayılarıyla kodluyordu. Bir makinenin "A"sı ötekinin anlamsız bir işaretiydi.

Görüntü: bir daktilo tuşu, yakın plan.

**ARŞİVCİ (dış ses):** 1963'te Amerikan standartlar kurumu ASCII'yi yayımladı: harflere, rakamlara ve işaretlere ortak sayılar veren bir tablo. 1967'deki revizyonla tablo bugün tanıdığımız biçimini aldı; küçük harfler de yerini buldu. Büyük A 65 oldu, küçük a 97, rakam sıfır 48.

Görüntü değişir: 1980'lerin hesap makineleri ve kişisel bilgisayarlar.

**ARŞİVCİ (dış ses):** Ondalıklı sayılarda da aynı dağınıklık vardı. Her üretici kayan noktalı sayıları kendi biçiminde saklıyordu; aynı hesap iki makinede iki ayrı sonuç verebiliyordu. 1985'te IEEE 754 standardı yayımlandı. Bugün neredeyse bütün işlemciler, `float` için 4 baytlık, `double` için 8 baytlık IEEE 754 biçimlerini kullanır.

Son görüntü: bir dünya haritası, üzerinde farklı alfabeler.

**ARŞİVCİ (dış ses):** ASCII yalnız İngilizce harfleri kapsıyordu. 1992'de tasarlanan UTF-8, dünyanın bütün yazılarını kodlarken ASCII karakterlerini tek baytta bıraktı; geri kalanlara iki, üç ya da dört bayt verdi. Ç, ş ve ğ bu ikinci gruptadır.

**DENİZ:** Yani benim adımdaki harflerin hepsi ASCII'de var. Ama "Deniz'in şehri Bodrum" desem, ş tek kutuya sığmıyor.

**BAYT:** Kimlik dairesine gelince göreceksin.

---

### Sahne 3 · KAYAN VİRGÜL KUYUMCUSU — İÇ · sabah (Perde 1: 0,1 neden tam yazılamaz?)

Deniz terazinin ekranına eğilir. Bayt ekranın arkasındaki kapağı açar: içeride, `0.1`'in gerçekten saklandığı 64 lamba yanıp sönüyor.

**BAYT:** Sana bir soru. 1'i 3'e böl, onluk sistemde yaz.

**DENİZ:** 0,3333… Bitmez. Bir yerde kesmem gerekir.

**BAYT:** İşte. Bilgisayar sayıları ikilik sistemde tutar. Senin 1/3'ü tam yazamadığın gibi, o da 0,1'i ikilikte tam yazamaz. Bir yerde keser. Kestiği yerde küçük bir kırıntı kalır.

Ekranda, kapağın arkasından okunan gerçek değerler belirir:

```
0.1  olarak saklanan:  0.1000000000000000055511151231257827...
0.2  olarak saklanan:  0.2000000000000000111022302462515654...
0.1 + 0.2 sonucu:      0.3000000000000000444089209850062616...
0.3  olarak saklanan:  0.2999999999999999888977697537484345...
```

*(Makine ayrıntısı, ileriki bir konu: Değerler IEEE 754 `double` biçiminde python ile doğrulandı. Bellekte `0.1 + 0.2` sonucu `3FD3333333333334`, `0.3` ise `3FD3333333333333` diye saklanır: 64 bitten yalnız en sondaki bitler farklı.)*

**DENİZ:** Toplam biraz yukarıda, 0,3'ün kendisi biraz aşağıda. İkisi aynı kutuya düşmüyor.

**BAYT:** Bir C programına soralım. `==` iki değer eşitse `1`, değilse `0` verir.

```c
#include <stdio.h>

int main(void)
{
    double a = 0.1;
    double b = 0.2;
    double toplam = a + b;
    printf("%d\n", toplam == 0.3);
    return 0;
}
```

Gerçek çıktı (`gcc -std=c17 -Wall -Wextra`):

```
0
```

**DENİZ:** Sıfır. Eşit değil.

**BAYT:** Bu yüzden kural: iki ondalıklı sayıyı `==` ile karşılaştırma. Bunun yerine aralarındaki farkın çok küçük bir sayıdan az olup olmadığına bakılır. O ölçümü kodda yapmak için koşullar gerekiyor; sezon 2'nin işi.

**DENİZ:** Yani: 0,1 ikilik sistemde tam yazılamaz, bu yüzden `0.1 + 0.2` tam olarak `0.3` etmez. Ondalıklı sayıları `==` ile karşılaştırma.

> **[BULMACA · çıktı tahmini]** Bu program ne yazdırır?
> ```c
> double toplam = 0.1 + 0.2;
> printf("%d\n", toplam == 0.3);
> ```
> A) 1 · B) 0 · C) 0.3 · D) Derlenmez
> **Çözüm:** B) 0. `0.1` ve `0.2` ikilikte tam yazılamaz; toplamları `0.3` olarak saklanan değerle bit bit aynı değildir. Bu tanımsız davranış değil: her seferinde 0 çıkar.

---

### Sahne 4 · KAYAN VİRGÜL KUYUMCUSU · ARKA ODA — İÇ · öğle (Perde 1: İki terazi)

Arka odada iki terazi. Küçüğü 4 baytlık bir kasaya oturtulmuş, üstünde **FLOAT** yazıyor. Büyüğü 8 baytlık, üstünde **DOUBLE**.

**BAYT:** Bunlara kayan noktalı (floating-point) sayı denir, çünkü virgülün yeri sayının büyüklüğüne göre kayar. Aynı bayt sayısıyla hem bir galaksinin uzunluğunu hem bir tozun ağırlığını tartabilirsin. Ama ekrandaki basamak sayısı sabit.

**DENİZ:** Kaç basamak?

**BAYT:** `float`: 4 bayt, yaklaşık 6–7 güvenilir basamak. `double`: 8 bayt, yaklaşık 15–16 basamak.

Bayt küçük teraziye 16.777.217 tane toz zerresi koyar. Ekranda 16.777.216 yazar. Bir zerre daha koyar; ekran kıpırdamaz.

```c
#include <stdio.h>

int main(void)
{
    float f = 16777217.0f;
    double d = 16777217.0;
    printf("%d\n", f == 16777216.0f);
    printf("%d\n", d == 16777216.0);
    return 0;
}
```

Gerçek çıktı:

```
1
0
```

**DENİZ:** `float` sekiz basamaklı iki sayıyı birbirinden ayıramıyor: ona göre 16777217 ile 16777216 aynı. `double` ayırıyor.

**BAYT:** Sabitlerin sonundaki `f`'yi gördün mü? `98.6` yazarsan bu bir `double` sabittir. `float` istiyorsan `98.6f` yazarsın. Ondalıklı sabitler varsayılan olarak `double`'dır.

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", 98.6f == 98.6);
    return 0;
}
```

Gerçek çıktı: `0`. *(Python ile doğrulandı: `98.6f` bellekte 98.59999847412109375 olarak saklanır; `98.6` ise `double` hassasiyetinde çok daha yakın bir değerdir.)*

**DENİZ:** Aynı sayıyı iki terazide tartınca bile eşit çıkmıyorlar.

**BAYT:** Bu yüzden aksi için bir neden yoksa `double` kullan. Kuyumcu bile büyük teraziyi seçer.

Kuyumcunun defteri açık. Bir müşteri 10,50 liralık bir yüzük almış, 1,75 lira indirim yapılmış. Defterde ondalıklı sayılarla tutulan hesaplar ay sonunda kuruş kuruş kaymış.

**DENİZ:** Para. Para ondalıklı tutulmamalı, değil mi?

**BAYT:** Tutarı kuruş cinsinden tamsayı olarak tut. Tamsayıda kırıntı olmaz.

```c
#include <stdio.h>

int main(void)
{
    int fiyat_kurus = 1050;
    int indirim_kurus = 175;
    int kalan_kurus = fiyat_kurus - indirim_kurus;
    printf("%d\n", kalan_kurus);
    return 0;
}
```

Gerçek çıktı: `875`. Yani 8 lira 75 kuruş, tam olarak.

**DENİZ:** Kaybolan kuruşların vakası kapandı. Kimse çalmamış; terazi ikilik konuşuyormuş.

**DENİZ:** Yani: `float` 4 bayt ve yaklaşık 6–7 basamak, `double` 8 bayt ve yaklaşık 15–16 basamak. Ondalıklı sabitler varsayılan olarak `double`; `float` sabiti `98.6f` diye yazılır. Aksi için neden yoksa `double`. Para kuruş cinsinden tamsayıyla tutulur.

> **[BULMACA · çoktan seçmeli]** Kuyumcu yeni bir kasa programı yazdırıyor. 12,99 liralık bir ürünün fiyatını nasıl saklamalı?
> A) `float fiyat = 12.99f;` · B) `double fiyat = 12.99;` · C) `int fiyat_kurus = 1299;` · D) `char fiyat = 12.99;`
> **Çözüm:** C. Ondalıklı türler 12,99'u ikilikte tam yazamaz; kırıntılar birikip kuruşları kaydırır. Kuruş cinsinden tamsayı tam ve kesindir. B, `float`'tan daha hassastır ama yine de tam değildir.

---

### Sahne 5 · TÜRLER ÇARŞISI · KİMLİK DAİRESİ — İÇ · öğleden sonra (Perde 2: `char` bir sayıdır)

Uzun bir resmî salon. Gişelerin arkasında dosya dolapları. Her harfin bir kimlik kartı var; kartın ön yüzünde harf, arka yüzünde bir sayı. Duvarda devasa bir tablo: **ASCII**.

Bir gişede, sıra bekleyen harfler: `A`, `B`, `a`, `0`, `7`.

**DENİZ:** Kartın ön yüzünde A, arka yüzünde 65.

**BAYT:** Bellekte kartın ön yüzü hiç durmaz. Yalnız arka yüzü durur. `char` 1 bayttır ve aslında bir tamsayıdır. Ekrana harf olarak çıkması, ekranın o sayıyı ASCII tablosundan okumasıdır.

**DENİZ:** Yani `char` bir kutu, içinde sayı. Harf, o sayının gözlüğü.

**BAYT** (gülümser gibi lambaları dalgalanır)**:** Geçen bölümden kalan gözlük merakı. Hadi, kimlik kartını bana yaz. Beni A yap.

> **[BULMACA · bit lambaları]** Bayt'ın lambalarını `'A'` karakterinin bellekteki değerine getir.
> Başlangıç: `00000000` → Hedef: `'A'` (ASCII)
> **Çözüm:** `01000001`. `'A'` = 65 = 64 + 1.

Bayt'ın lambaları `01000001` olur. Bayt kendini aynada görür, bir an bir harfe dönüşmüş gibi.

**BAYT:** Şimdi bana bir ekle.

Deniz dokunur: `01000010`.

**DENİZ:** 66. Tabloya bakıyorum… B.

Bayt terminale yazar:

```c
#include <stdio.h>

int main(void)
{
    char harf = 'A';
    printf("%c\n", harf + 1);
    printf("%d\n", harf);
    printf("%d\n", 'a');
    printf("%d\n", '0');
    return 0;
}
```

Gerçek çıktı:

```
B
65
97
48
```

**DENİZ:** `%c` sayıyı harf gözlüğüyle yazdırıyor, `%d` sayı gözlüğüyle. Aynı kutu, iki gözlük. Geçen bölümün kavgası burada da var.

Gişede `7` harfi öne çıkar. Kimlik kartının arkasında: 55.

**DENİZ:** Dur. Rakam 7'nin kartında 55 yazıyor.

**BAYT:** Çünkü `'7'` bir karakter, `7` bir sayı. Tek tırnaktaki `'7'`, 55 sayısına karşılık gelen karakterdir. İkisi aynı şey değildir.

**DENİZ:** Peki elimde `'7'` karakteri var, ben 7 sayısını istiyorum.

**BAYT:** Rakamlar ASCII'de sıralı dizilmiş: `'0'` 48, `'1'` 49 … `'7'` 55. `'0'`'ı çıkarırsan rakamın kendisi kalır.

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", '7' - '0');
    printf("%d\n", '7');
    return 0;
}
```

Gerçek çıktı:

```
7
55
```

**DENİZ:** 55 eksi 48: 7. Ve `"42"` diye çift tırnakla yazarsam, o da sayı değil, metin.

**DENİZ:** Yani: `char` 1 bayttır ve aslında bir tamsayıdır; ASCII tablosu hangi sayının hangi karakter olduğunu söyler: `'A'` = 65, `'a'` = 97, `'0'` = 48. `'A' + 1` = `'B'`; `'7' - '0'` = 7; `'7'` ile `7` farklıdır.

> **[BULMACA · eşleştir]** Kimlik kartlarını arka yüzleriyle eşleştir.
> `'a'` → 97 · `'0'` → 48 · `'7' - '0'` → 7 · `'A' + 1` → `'B'` (66)
> **Çözüm:** Rakam karakterleri 48'den, büyük harfler 65'ten, küçük harfler 97'den başlar.

---

### Sahne 6 · KİMLİK DAİRESİ · ARŞİV DOLABI — İÇ · öğleden sonra (Perde 2: Tek tırnak, çift tırnak, ş)

Dairenin arka odası. İki ayrı çekmece: biri **TEK TIRNAK**, öbürü **ÇİFT TIRNAK**.

Tek tırnak çekmecesinde `'A'` tek bir kutuda duruyor. Çift tırnak çekmecesinde `"A"` iki kutu kaplıyor: birinde `41`, yanındakinde `00`.

**DENİZ:** Aynı A, iki kutu. İkinci kutudaki sıfır kim?

**BAYT:** Sonlandırıcı. `'\0'`, değeri 0 olan karakter. Çift tırnak bir dize (string) oluşturur ve her dizenin sonunda "burada bitiyorum" diyen bir sessiz bekçi durur. `"A"` iki bayttır: `'A'` ve `'\0'`.

Bayt tartıdan ödünç aldığı bir aleti çıkarır:

```c
#include <stdio.h>

int main(void)
{
    printf("%zu\n", sizeof("A"));
    printf("%zu\n", sizeof("ş"));
    return 0;
}
```

Gerçek çıktı (kaynak dosya UTF-8):

```
2
3
```

**DENİZ:** "ş" üç bayt mı?

**BAYT:** İkisi ş'nin kendisi: UTF-8'de `C5 9F`. Üçüncüsü yine sonlandırıcı. Türkçe karakterler ASCII'de yoktur; günümüzde genelde UTF-8 ile 2 bayt olarak kodlanır.

**DENİZ:** Yani `char c = 'ş';` yazsam…

**BAYT:** Tek bir `char`'a sığmaz. Bir kutuya iki baytlık bir eşya koymaya çalışırsın. Bu sezon harflerini ASCII'den seç; Türkçe metinle çalışmanın yolu ileriki bir konu.

Deniz kendi adının kartlarını çekmeceden çıkarır: D, e, n, i, z. Hepsi tek kutu. Sonra şehrinin adını düşünür ve gülümser: Bodrum da tek kutularla yazılıyor.

**DENİZ:** Yani: tek tırnak karakter, çift tırnak dizedir. `"A"` iki bayttır (`'A'` + `'\0'`). Türkçe karakterler UTF-8'de 2 bayttır ve tek bir `char`'a sığmaz.

---

### Sahne 7 · KİMLİK DAİRESİ · KAÇIŞ KAPISI — İÇ · akşamüstü (Perde 2: Ters eğik çizgi)

Dairenin yan kapısı. Kapının üstünde tek bir işaret: `\`. Bu kapıdan geçen her karakter kılık değiştiriyor.

İçeriden bir `\n` çıkar. İki karakter gibi görünüyor: ters eğik çizgi ve n. Ama kimlik kartında tek bir sayı var: 10.

**DENİZ:** İki karakter yazıyorum, tek karakter çıkıyor.

**BAYT:** Kaçış dizileri (escape sequences). Yazdırılamayan ya da özel anlamı olan karakterler `\` ile yazılır. Her biri **tek bir** karakterdir. `\` derleyiciye "sonraki harfi düz okuma, özel anlamına bak" der.

Kapının yanında bir pano:

| Dizi | Anlamı | Değeri |
|---|---|---|
| `\n` | Yeni satır (newline) | 10 |
| `\t` | Sekme (tab) | 9 |
| `\\` | Ters eğik çizginin kendisi | 92 |
| `\'` | Tek tırnak | 39 |
| `\"` | Çift tırnak (dize içinde) | 34 |
| `\0` | Boş karakter (null character); dizelerin sonu | 0 |
| `\r` | Satır başı (carriage return) | 13 |
| `\a` | Uyarı sesi (bell) | 7 |

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", '\n');
    printf("%d\n", '\t');
    printf("%d\n", '\\');
    printf("%d\n", '\0');
    printf("%zu\n", sizeof("\n"));
    return 0;
}
```

Gerçek çıktı:

```
10
9
92
0
2
```

**DENİZ:** `sizeof("\n")` 2. Bir `\n`, bir de sonlandırıcı. Demek `\n` gerçekten tek karakter.

**BAYT:** Ya `\\` neden gerekli, onu söyle.

**DENİZ:** Çünkü tek `\` yazarsam derleyici "kaçış başlıyor" sanar. Ters çizginin kendisini istiyorsam onu da kaçırmam gerekir.

Kapıdan bir mektup geçmeye çalışır. Kapıda takılır. Dilek'in tercüme odasından bir not gelir: kırmızı.

> **[BULMACA · hatayı bul]** Bayt bir alıntı yazdırmak istedi. Hangi satır hatalı ve neden?
> ```c
> #include <stdio.h>
>
> int main(void)
> {
>     printf("Bayt dedi ki: "Merhaba"\n");
>     return 0;
> }
> ```
> Dilek'in gerçek notu:
> ```
> h.c:5:28: error: expected ')' before 'Merhaba'
>     5 |     printf("Bayt dedi ki: "Merhaba"\n");
>       |           ~                ^~~~~~~
>       |                            )
> ```
> **Çözüm:** 5. satır. Dizenin içindeki ikinci `"` dizeyi erkenden bitiriyor; derleyici `Merhaba`'yı dizenin dışında, anlamsız bir ad olarak görüyor. Dize içindeki çift tırnaklar `\"` diye yazılmalı: `printf("Bayt dedi ki: \"Merhaba\"\n");`

**DENİZ:** Yani: kaçış dizileri `\` ile başlar ve her biri tek bir karakterdir. `\n` yeni satır, `\t` sekme, `\\` ters çizgi, `\"` dize içinde çift tırnak, `\0` değeri 0 olan ve dizelerin sonunu işaretleyen karakter.

---

### Sahne 8 · TÜRLER ÇARŞISI · ÇARŞI TARTISI — DIŞ · gün batımı (Perde 3: `sizeof`)

Meydanın ortasında devasa bir kantar. Üstünde **SIZEOF** yazıyor. Tuhaf bir kantar: hiçbir şey üstüne çıkmadan ekranında sayılar beliriyor.

**DENİZ:** Daha yük gelmeden ağırlığı biliyor.

**BAYT:** Çünkü `sizeof` bir fonksiyon değil, bir **operatör**dür. Sonucu program çalışmadan, derleme sırasında hesaplanır. Dilek tercüme ederken türün boyunu zaten bilir; boşluğa sayıyı oraca yazar.

**DENİZ:** Kanıtla.

Bayt kantara bir kutu yaklaştırır. Kutunun içinde bir talimat: "çıkmadan önce içindekine 100 ekle."

```c
#include <stdio.h>

int main(void)
{
    int x = 5;
    size_t boyut = sizeof(x = x + 100);
    printf("%zu\n", boyut);
    printf("%d\n", x);
    return 0;
}
```

Gerçek çıktı:

```
4
5
```

**DENİZ:** `x` hâlâ 5. Atama hiç yapılmadı.

**BAYT:** Kantar yalnız kutunun türüne baktı: `int`, 4 bayt. İçindeki talimatı çalıştırmadı, çünkü çalıştırma zamanı gelmemişti. Bu bir gösteri; gerçek kodda `sizeof`'un içine atama koyma.

**DENİZ:** Ve sonucu `%zu` ile yazdırıyoruz.

**BAYT:** Çünkü `sizeof`'un sonucu `size_t` türündedir: geçen bölümün işaretsiz boyut türü. `printf` ile `%zu` kullanılarak yazdırılır.

Kantarın bir köşesine çivilenmiş tek bir levha: **`sizeof(char)` = 1. HER ZAMAN.**

**DENİZ:** Neden `char` her zaman 1 de ötekiler değil?

**BAYT:** Çünkü `sizeof`'un birimi `char`'ın kendisi. Ötekiler sisteme bağlı; `long`'u hatırla. Boyutu ezberlemek yerine `sizeof` kullanırsan kodun her makinede doğru tartar. Bu, taşınabilir (portable) kod demek.

**DENİZ:** Yani: `sizeof` bir türün ya da değişkenin kaç bayt olduğunu verir; fonksiyon değil operatördür ve sonucu derleme sırasında hesaplanır. Sonucu `size_t`'dir, `%zu` ile yazdırılır. `sizeof(char)` her zaman 1'dir; boyutları ezberleme, `sizeof` kullan.

> **[BULMACA · boşluk doldur]** `sizeof`'un sonucunu yazdırmak için boşluğa ne gelir?
> ```c
> printf("___\n", sizeof(double));
> ```
> **Çözüm:** `%zu`. `sizeof`'un sonucu `size_t` türündedir.

---

### Sahne 9 · TÜRLER ÇARŞISI · BOŞ DÜKKÂN — İÇ · alacakaranlık (Perde 3: `void`)

Çarşının son dükkânı. Tabelası var ama içi tamamen boş. Tabelada tek kelime: **VOID**.

**DENİZ:** Dükkân var, mal yok.

**BAYT:** `void`, "hiçbir tür, boş" demek. Üç yerde karşına çıkar.

Bayt duvara üç kapı çizer.

**BAYT:** Birinci kapı: değer döndürmeyen fonksiyonlar. Dönüş türü `void` olan bir fonksiyon iş yapar ama geriye bir şey vermez. Kalıp: `void fonksiyon_adı(...)`.

**DENİZ:** `main` ise `int` döndürüyordu, Kapı Görevlisi'ne durum kodu bıraktığı için.

**BAYT:** Doğru. İkinci kapıyı da ondan tanıyorsun: parametre almayan fonksiyon. `int main(void)` diye yazdığın her seferde, parantezin içindeki `void` "dışarıdan hiçbir şey almıyorum" diyor.

**DENİZ:** Üçüncü kapı kilitli.

**BAYT:** `void *`. Türü belirsiz işaretçi. O kapı ileriki bir konuda açılıyor.

**DENİZ:** Yani: `void` "hiçbir tür / boş" demektir: değer döndürmeyen fonksiyonların dönüş türünde, parametre almayan fonksiyonlarda `(void)` olarak ve türü belirsiz işaretçilerde `void *` olarak karşıma çıkar.

Dükkândan çıkarlar. Hava kararmıştır. Kıyı Feneri'nin ışığı, ilk kez çarşının tam üstüne düşüyor.

---

### Sahne 10 · KIYI FENERİ — DIŞ · gece (Final: Sis'in sırrı)

Sezonun başladığı yer. Kayalık bir burun, üstünde fener. Feneri çevreleyen alçak bir duvar; duvarın üstünde yazı: **STANDART BURADA BİTER**. Ötesi Sis.

Sis bu gece her zamankinden yakın. Kıvrılıyor, duvara kadar geliyor, geri çekiliyor.

**DENİZ:** Altı bölüm boyunca her vaka buraya çıktı. Artık soracağım.

Deniz duvarın dibine oturur. Bayt omzunda.

**DENİZ:** Sis kim, Bayt? Programları kaçıran o mu?

**BAYT** (lambaları çok yavaş, `00011000`)**:** Sis kimse değil. Sis bir yer. C'nin kurallarının hiçbir şey söylemediği yer.

**DENİZ:** Kötü değil mi?

**BAYT:** Kötü de değil, iyi de değil. Standart bir harita gibi. Harita "burada şu olur" der. Sis, haritanın boş bıraktığı yer. Oraya giren bir şey bazen sağlam çıkar, bazen çıkmaz. Bazen bugün sağlam, yarın değil.

Sis duvarın üstünden bir şey bırakır: buruşmuş bir kâğıt. Deniz açar. Kendi el yazısı. Pilotta, ekrana çekilmeden önce yazdığı ilk program.

```c
#include <stdio.h>

int main(void)
{
    int puan;
    printf("%d\n", puan);
    return 0;
}
```

**DENİZ:** Bu benim. İki kere çalıştırmıştım, iki farklı sayı çıkmıştı. Her şey bununla başladı.

**BAYT:** Bellek Sokağı'nı hatırla. Boş sanılan evdeki eşyalar.

**DENİZ** (yavaşça)**:** `int puan;` Bildirdim ama ilklendirmedim. Fonksiyonun içinde. Kutuda önceki kiracının eşyası kaldı: çöp değer. C kutuyu benim için temizlemedi. Ve ben onu okudum.

Dilek'in notu, fenerin ışığında yeniden belirir: pilot gecesi uyarılar kapalı olduğu için hiç çıkmamış, Deniz'in ancak limandaki bekçi defterinde gördüğü not:

```
puan.c: In function 'main':
puan.c:6:5: warning: 'puan' is used uninitialized [-Wuninitialized]
    6 |     printf("%d\n", puan);
      |     ^~~~~~~~~~~~~~~~~~~~
puan.c:5:9: note: 'puan' was declared here
    5 |     int puan;
      |         ^~~~
```

**DENİZ:** `-Wall -Wextra` açık olsaydı, Dilek ilk gün söyleyecekti.

**BAYT:** Bu çarşının makinesinde o program bir kez `32766` yazdı. Senin makinende başka bir şey yazdı, ertesi gün yine başka. Hangi sayının çıkacağını hiçbir kural söylemiyor. İşte Sis.

Deniz ayağa kalkar. Sisin kıyısına kadar yürür. Bütün vakaları yan yana koyar, sesli düşünür.

**DENİZ:** Pilotta ilklendirilmemiş değişken. Bellek Sokağı'nda çöp değer. Çarşıda taşan bakiye: işaretli taşma. Hepsi aynı yere çıktı. Hiçbiri bir hırsız değildi. Hepsi, kuralın sustuğu yere adım atmaktı.

**BAYT:** C seni korumaz. Python bir hatada uyarır; C sana güvenir ve söylediğini yapar. Kuralı bilen oraya girmez.

**DENİZ:** O zaman Sis'ten korkmam gerekmiyor. Haritayı bilmem gerekiyor.

Sis, sanki duymuş gibi, bir adım geri çekilir. Fener tam bir tur döner.

**DENİZ:** Yani: tanımsız davranış (UB) bir düşman değil; standardın ne olacağını söylemediği yerdir. Program çökebilir, yanlış sonuç verebilir ya da çalışıyor gibi görünebilir. Değişkenleri ilklendir, taşmayı önceden kontrol et, uyarıları aç: Sis'e girme.

---

### Sahne 11 · MAIN KAPISI — DIŞ · gece yarısı (Final: Eve dönüş)

Sezonun üçüncü bölümündeki büyük kapı. Kapı Görevlisi her zamanki yerinde; elinde bir defter, defterde boş bir satır: **DURUM KODU: ___**.

Deniz'in elinde, Sis'ten çıkan kâğıdın düzeltilmiş hali. Sahnede yeniden yazıyor:

```c
#include <stdio.h>

int main(void)
{
    int puan = 0;
    printf("%d\n", puan);
    printf("Eve dönüyorum.\n");
    return 0;
}
```

Dilek uzaktan bakar; bu kez not yok. Kâzım paketi açar, Rıza `printf`'i kütüphaneden getirip yerine bağlar. Saat, dev işlemci, bir an tüm ışıklarını yakar ve programı tek bir nefeste çalıştırır.

```
$ gcc -std=c17 -Wall -Wextra eve_donus.c -o eve_donus
$ ./eve_donus
0
Eve dönüyorum.
$ echo $?
0
```

**KAPI GÖREVLİSİ:** `main` bitti. Durum kodu: sıfır. Başarı.

Görevli defterdeki boş satıra 0 yazar ve mühürler.

**DENİZ:** Neden sıfırın başarı olduğunu kapıda, ilk geldiğimde sormuştum. Hâlâ biraz tuhaf.

**KAPI GÖREVLİSİ:** Başarının tek bir yolu var, başarısızlığın pek çok. Sıfır "sorun yok" der. Öteki sayılar "neyin sorun olduğunu" anlatmak için ayrılır.

Kapı aralanır. Ardında beyaz bir ışık: Deniz'in odası, ekranın öbür yüzünden görünüyor.

Deniz döner. Bayt omzundan iner, kapının eşiğinde, Bellek Sokağı tarafında kalır.

**DENİZ:** Gelmiyor musun?

**BAYT** (lambaları `00000001`, sonra hızla `11111111`'e yanar, sonra yine söner)**:** Ben bir baytım, Deniz. Benim evim burası. Ama şunu bil: yazdığın her programda, her değişkende bir yerlerde ben varım. Sekiz lamba. `int` yazdığında dört kardeşimle beraber.

**DENİZ:** Bir dahaki programda seni ilklendireceğim. Söz.

**BAYT:** Biliyorum. Bu yüzden Sis'ten korkmuyorum artık.

Bayt son bir kez yanar: `01000010`. Deniz gülümser; artık okuyabiliyor: 66. B.

**DENİZ:** B. Bayt.

Deniz kapıdan geçer. Işık.

---

### Sahne 12 · DENİZ'İN ODASI — İÇ · gece, 03:13 (Final: Son kare)

Pilotun ilk karesi. Aynı oda, aynı masa. Saat 03:13: pilottaki son karenin bir dakika sonrası. Ekranda terminal açık; son satırda `0`.

Deniz sandalyesinde. Ellerine bakar, ekrana bakar. Defteri açık; son sayfada kendi el yazısıyla:

> `char` bir tamsayıdır. Sis bir yerdir. Bayt = B.

Klavyenin köşesindeki küçük durum ışığı bir an yanıp söner. Deniz bir an duraksar, sonra yine gülümser.

Ekranda bir pencere kendiliğinden açılır. Yeni bir dosya. Adı: `sezon2.c`. İçinde tek bir satır:

```c
// Sezon 2: operatörler, koşullar, döngüler
```

İmleç yanıp söner. Bekler.

Kararma.

---

### Akılda tut

- Tamsayı için `int`, ondalıklı için `double` varsayılan seçimlerdir; `float` 6–7, `double` 15–16 basamak taşır.
- İşaretli taşma UB'dir; işaretsiz taşma sarılır.
- Ondalıklı sayıları `==` ile karşılaştırma: 0,1 ikilikte tam yazılamaz, `0.1 + 0.2` tam `0.3` etmez. Parayı kuruş cinsinden tamsayıyla tut.
- `char` bir tamsayıdır (`'A'` = 65, `'0'` = 48); `'A'` karakter, `"A"` iki baytlık dizedir. Kaçış dizilerinin her biri tek karakterdir; `\0` dizelerin sonunu işaretler.
- Boyutları ezberleme, `sizeof` kullan: derleme sırasında hesaplanır, sonucu `size_t`'dir, `%zu` ile yazdırılır. `void` "boş" demektir ve üç yerde çıkar.

### Sonraki bölümde · Sezon 2 fragmanı

*Siyah ekran. Bir imleç. Sonra bir ses, tanıdık: sekiz küçük lambanın tıkırtısı.*

*Makine Diyarı'nın haritası açılıyor. Türler Çarşısı'nın ötesinde, sisin geri çekildiği yerde yeni bir yol beliriyor: Operatörler Atölyesi, burada `+` ve `-`'nin kardeşleri `/` ve `%` çalışıyor, ve 7'yi 2'ye bölünce neden 3,5 değil de 3 çıktığı ilk kez soruluyor. Yolun ortasında bir yol ayrımı: her tabelanın üstünde bir koşul. Ve en uçta, kendi kuyruğunu yakalayan bir dönme dolap: döngüler. Bir kez binen, koşul bitene kadar inmez.*

*Ve haritanın köşesinde, sisin içinde yanıp sönen sekiz lamba: `01000010`.*

**C: Makinenin Dili · Sezon 2 · Yakında.**
