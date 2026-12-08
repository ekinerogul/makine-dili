## Bölüm 1 · Sis Kıyısı

*Gece yarısı iki kez çalıştırılan bir program iki farklı sayı söyler; cevabı arayan Deniz kendini ekranın içinde, bir fenerin dibinde, sekiz lambalı bir yabancıyla bulur.*

**Konular:** Tanımsız davranış (UB), C99/C11/C17/C23, kalıp satırları · C neden özel?

---

### Sahne 1 · DENİZ'İN ODASI — İÇ · gece, 02:47 (Giriş · UB)

Oda karanlık. Tek ışık, Mac mini'nin ekranından gelen soğuk mavi. Masada açık bir defter: ilk C notları elle, eksiksiz geçirilmiş; kenarda kurşun kalemle iki küçük **?** işareti. Dışarıda Bodrum susmuş; yalnız buzdolabının uğultusu ve klavyenin tıkırtısı.

Ekranda kısa bir dosya: `puan.c`.

```c
#include <stdio.h>

int main(void)
{
    int puan;
    printf("%d\n", puan);
    return 0;
}
```

**DENİZ:** (kendi kendine, yarı esneyerek) Kutuyu açtım, içine bakıyorum. Ne olabilir ki?

Terminale yazar. Derleyici hiçbir şey söylemez; sessizlik bir onay gibi durur.

```text
$ gcc puan.c -o puan
$ ./puan
21845
```

**DENİZ:** Yirmi bir bin… Ben oraya hiçbir şey koymadım.

Bir kez daha Enter'a basar.

```text
$ ./puan
-1294016
```

*(Not: Buradaki sayılar örnektir. Gerçekte ne çıkacağını kimse söyleyemez; bölümün sırrı da bu.)*

Deniz donup kalır. Aynı dosya, aynı komut, iki farklı cevap. İmleç yanıp söner: bir, iki, üç. Dördüncüde sönmez. Ekranın ortasında küçük bir nokta belirir, sonra bir girdap gibi açılır. Odanın ışıkları ekrana doğru eğilir, defterin sayfaları hışırdar.

**DENİZ:** (fısıltıyla) Neden iki kere çalıştırınca farklı sayı çıkıyor?

Cevap yerine ekran onu içine çeker. Sandalye boş kalır. Terminalde imleç yeniden yanıp sönmeye başlar.

---

### Sahne 2 · JENERİK NOTU — İÇ · siyah ekran (1.1)

Siyah ekran. Bir lambanın yanıp sönme sesi: *tık… tık-tık.* Beyaz harflerle tek satır belirir: **C: Makinenin Dili**. Altında, daktilo sesiyle: *"Bu dizide anlatılan her kural gerçektir. Yalnız manzara uydurmadır."* Müzik: alçak bir synth, kahverengi gürültü, uzaktan bir sis düdüğü.

---

### Sahne 3 · EKRANIN İÇİ — İÇ · zamansız (1.1)

Deniz, ışıktan bir boşlukta yavaşça düşer. Etrafından geçen şeyler sayılar değil, harfler: `i`, `n`, `t`, `;`. Ayakları yumuşak, karanlık bir zemine değer. Zemin bir ızgara: her karesinin köşesinde silik bir numara.

Önünde, avuç içi kadar bir şey havada asılı duruyor. Yan yana dizilmiş sekiz küçük lamba. Lambalar Deniz'i görünce sırayla yanar, hepsi birden parlar: **11111111**.

**BAYT:** Sonunda biri geldi. Hem de gece üçte. Saygı duydum.

**DENİZ:** (bir adım geri) Sen… ne kadar küçüksün. Ne olduğunu sorabilir miyim?

**BAYT:** Sorabilirsin, cevap da veririm, çünkü burada kimse sorudan kaçmaz. Ben Bayt'ım. Sekiz lambam var; her biri ya yanar ya söner. Lamba dediğin **bit** (bit): 0 ya da 1. Sekizi bir araya gelince ben olurum: bir **bayt** (byte).

**DENİZ:** Yani sen bir baytsın. Gerçekten.

**BAYT:** (lambaları bir an 00000001'e düşer, utangaç) Gerçekten. Biraz kısayım ama bütün bilgisayarın en küçük adresli birimi benim. Bellekte her kutucuğun içinde benim gibi biri oturur.

**DENİZ:** Peki ben neredeyim?

**BAYT:** Makine Diyarı'nda. Senin yazdığın her şeyin yaşadığı yerde. Sen buna "bilgisayarın içi" de diyebilirsin.

> **[BULMACA · bit]** Bayt, kendini tanıtmak için Deniz'den bir şey ister: "Kaç lambam olduğunu, yine lambalarımla göster." Deniz lambalara dokunarak **8** sayısını yakmalı.
>
> **Çözüm:** `00001000`. Sağdan sola lambaların değeri 1, 2, 4, 8, 16, 32, 64, 128'dir. 8 için yalnız dördüncü lamba yanar. (İkilik sistemin ayrıntısı ileriki bir konu; şimdilik lambaları saymak yeter.)

**BAYT:** (lambası 00001000'da kalır, sonra gururla 11111111) İşte: sekiz.

**DENİZ:** Yani: bit tek bir 0 ya da 1; sekiz bit yan yana bir bayt. Sen de bunun ete kemiğe bürünmüş haliysen…

**BAYT:** Lambaya bürünmüş. Et yok bende.

---

### Sahne 4 · ARŞİV — İÇ · belgesel, 1969 (1. bölüm girişi)

Görüntü siyah-beyaza döner. Hafif film tanesi, projektör vızıltısı. Uzun, gri koridorlar; dolap büyüklüğünde makineler; delikli kâğıt şeritleri. Deniz ve Bayt, bir sinema salonunun en arka sırasında oturur gibi izler.

**ARŞİVCİ:** (dış ses, sakin, belgesel tonu) New Jersey. Bell Laboratuvarları (Bell Labs). 1969.

**ARŞİVCİ:** Ken Thompson ve Dennis Ritchie, burada küçük bir işletim sistemi üzerinde çalışmaya başlar. Adı sonradan UNIX olacaktır. İlk sürüm, PDP-7 adlı bir bilgisayarda, assembly diliyle yazılır.

**ARŞİVCİ:** Assembly, bir makinenin komutlarına çok yakındır. Bir makine için yazılan assembly, başka bir makinede çalışmaz. Her yeni bilgisayar, programın baştan yazılması demektir.

Ekran bir sonraki makineye geçer: daha küçük, ön panelinde sıra sıra anahtarlar ve lambalar olan bir kasa.

**BAYT:** (kendi lambalarına bakarak, fısıltıyla) Akrabalar.

**ARŞİVCİ:** Thompson, bu dönemde B adında bir dil yazar. B'de tür yoktur: her değer, makinenin tek bir "kelimesi" sayılır.

**DENİZ:** (fısıltıyla Bayt'a) Tür yoksa bilgisayar bir sayının ne olduğunu nasıl biliyor?

**BAYT:** Bilmiyor. Hikâyenin geri kalanı tam da bu.

---

### Sahne 5 · ARŞİV — İÇ · belgesel, 1972–1978 (1. bölüm girişi)

Yeni bir makine: PDP-11. Arşiv görüntüsünde bellek, kelime kelime değil **bayt bayt** numaralandırılmış bir şerit olarak çizilir.

**ARŞİVCİ:** Yeni makine PDP-11, belleği baytlarla adresler. B'nin "her şey bir kelime" fikri burada zorlanır. Dennis Ritchie, B'nin üzerine türler ekler: karakter için bir tür, tam sayı için bir tür.

**ARŞİVCİ:** 1972. Bell Laboratuvarları'nda, UNIX'i yazmak için geliştirilen bu dilin adı: C.

**ARŞİVCİ:** 1973'te UNIX'in büyük kısmı C ile yeniden yazılır. Artık işletim sistemi, tek bir makinenin assembly'sine sıkı sıkıya bağlı değildir. Bu, UNIX'in ileride başka makinelere taşınmasının yolunu açar.

**ARŞİVCİ:** 1978'de Brian Kernighan ve Dennis Ritchie'nin *The C Programming Language* kitabı yayımlanır. Okurlar ona yazarlarının baş harfleriyle K&R der.

Görüntü yavaşça renklenir. Bugüne gelir: bir çamaşır makinesinin devre kartı, bir araba konsolu, bir sunucu odası, bir dizüstünde açık bir Python penceresi.

**ARŞİVCİ:** Bugün Linux çekirdeği, Windows çekirdeğinin büyük kısmı, çamaşır makinelerinden araba elektroniğine gömülü cihazlar ve Python gibi başka dillerin kendisi C ile yazılıdır.

**DENİZ:** Python'un kendisi mi? Python'u çalıştıran program C ile mi yazılı?

**BAYT:** (lambaları 10101010, bilmiş bir dalga) Python'a sorarsan "ben özgürüm" der. Altına bakarsan C görürsün.

**DENİZ:** Yani: C, 1972'de Bell Labs'te UNIX'i yazmak için doğdu, B'nin üzerine türler eklenerek. Bugün başka dillerin bile altında duruyor.

---

### Sahne 6 · KIYI YOLU — DIŞ · alacakaranlık (1.1)

Renkler geri gelir. Deniz ve Bayt, ızgaralı zeminin bittiği yerde bir kıyı yolunda yürür. Bir tarafta deniz gibi akan, ışıklı bir veri; öbür tarafta uzakta bir liman, bir kapı, numaralı evlerden oluşan bir sokak ve renkli tenteli dükkânlar. Yolun sonunda bir fener.

**DENİZ:** Neden herkes C'yi bu kadar ciddiye alıyor? Python da var, JavaScript de.

**BAYT:** Dört sebep. Yürürken göstereyim.

Bayt yol kenarındaki bir evin kapısına süzülür. Kapının üstünde pirinç bir plaka: **0x7ffc…**

**BAYT:** Bir: **düşük seviyeye yakın** (low-level). C'de bellekle doğrudan çalışırsın. Bir değişkenin bellekte nerede durduğunu görebilir, o kapı numarasına, yani **adrese**, doğrudan gidebilirsin.

**DENİZ:** Diğer dillerde göremiyor muyum?

**BAYT:** Çoğunda kapılar boyalı duvarla kapatılmış. Burada kapı numarası yazılı.

Yoldan bir kurye geçer; elinde kalın, çevrilmiş bir kitap. Durmadan, koşarak.

**BAYT:** İki: **hızlıdır.** C kodu çalışmadan önce doğrudan makine diline çevrilir. Program çalışırken yanında onu satır satır okuyan başka bir program, yani **yorumlayıcı** (interpreter), yoktur. Kurye çeviriyi yolda yapmıyor; kitap önceden çevrilmiş.

Bayt, sırtındaki minicik çantayı gösterir. Çantada üç dört alet var; o kadar.

**BAYT:** Üç: **küçüktür.** Dilin kendisinde az kural var. Ekrana yazmak, matematik, metin işleri… bunlar dilin içinde değil, **kütüphanelerde** (library). İhtiyacın olunca kasabadaki atölyeden ödünç alırsın.

Yol bir iskeleye çıkar. İskelenin kenarında korkuluk yok. Karşı kıyıdaki başka bir iskelede ise yüksek, sarı korkuluklar ve bir uyarı tabelası var: *"Python İskelesi — Dikkat, düşebilirsiniz."*

**BAYT:** Dört: **seni korumaz.** Python bir hatada seni uyarır. C ise çoğu zaman sana güvenir ve söylediğini yapar. Yanlış adrese yazarsan, yazar.

**DENİZ:** (iskelenin kenarından aşağı bakarak) Bu biraz ürkütücü.

**BAYT:** (lambaları 00111100, yumuşak) Ürkütücü değil, dürüst. Bu yüzden C öğrenmek dikkatli düşünmeyi de öğretir. Korkuluk yoksa, nereye bastığına bakarsın.

> **[BULMACA · eşleştir]** Kıyı yolundaki dört görüntüyü C'nin dört özelliğiyle eşleştir.
>
> - Kapının üstündeki numara plakası → Düşük seviyeye yakın: belleğe ve adreslere doğrudan erişirsin
> - Önceden çevrilmiş kitabı taşıyan kurye → Hızlı: kod önceden makine diline çevrilir, araya yorumlayıcı girmez
> - Üç aletli minik çanta → Küçük: dilde az kural vardır, gerisi kütüphanelerden gelir
> - Korkuluksuz iskele → Seni korumaz: C sana güvenir, yanlış adrese yazarsan yazar
>
> **Çözüm:** Yukarıdaki eşleşmeler. Dördü bir arada C'yi hem güçlü hem dikkat isteyen bir dil yapar.

**DENİZ:** Yani: düşük seviyeye yakın, hızlı, küçük ve beni korumayan bir dil. Gücü de tehlikesi de aynı yerden geliyor.

**BAYT:** (11111111) Defterine bunu yaz.

---

### Sahne 7 · KIYI FENERİ — İÇ · gece (Giriş · C sürümleri)

Fenerin içi dar, taş bir sarmal merdiven. Duvarlara oyulmuş yazıtlar, her biri farklı renkte bir taşta, bir ağacın yaşı gibi üst üste. Merdivenin ışığı yukarıdan, döne döne iner.

En alttaki, aşınmış taş: **C89 / C90**. Hemen üstünde: **C99**. Sonra **C11**, **C17**, en üstte henüz parlak, yeni oyulmuş: **C23**.

**DENİZ:** Bunlar ne? Mezar taşı gibi.

**BAYT:** Tam tersi. Doğum yazıtları. Fener, C'nin kurallarının yazılı olduğu yer: **standart** (standard). Bütün derleyiciler bu kurallara göre çalışmaya söz verir. Kurallar zaman zaman güncellenir; her güncelleme duvara bir yazıt olarak eklenir.

**DENİZ:** Sayılar yıl mı?

**BAYT:** Yıl. C99 bin dokuz yüz doksan dokuz, C11 iki bin on bir, C17 iki bin on yedi, C23 iki bin yirmi üç. En alttaki taş, kuralların ilk kez ortak bir standart olarak yazıldığı zaman: 1989'da Amerika'da ANSI, 1990'da uluslararası ISO.

Deniz C99 taşına dokunur. Taşın üstünde küçük bir kabartma: iki eğik çizgi, `//`.

**BAYT:** Bazı taşlar dile yeni şeyler getirdi. Mesela satır sonuna kadar süren `//` yorumu C99 ile geldi. Ayrıntısını Main Kapısı'nda göreceksin.

**DENİZ:** Ben hangisiyle öğreniyorum?

**BAYT:** Bu dizi **C17**'yi temel alıyor. C23'teki farkları da ayrıca not ediyor. Yani senin pusulan şu taş. (C17'nin önünde lambaları 00010001, iki ışıklı bir selam)

**DENİZ:** Yani: C99, C11, C17, C23 C standardının sürümleri; sayı yılı gösteriyor. Bu dizi C17'ye göre yazılmış.

---

### Sahne 8 · KIYI FENERİ, KAPI EŞİĞİ — İÇ · gece (Giriş · kalıp satırları)

Merdivenin tepesinde ışık odasına açılan ağır bir kapı. Kapının kilidinin yerinde bir taş tablet. Tablete oyulmuş bir satır var, ama kelimeleri tuhaf: Türkçe.

`tür ad = değer;`

**DENİZ:** Bu C mi? "tür" diye bir anahtar kelime yok ki.

**BAYT:** Doğru gördün. Bu bir **kalıp** (syntax) satırı. Örnek değil, bir yapının **iskeleti**. `tür`, `ad`, `değer` gibi Türkçe kelimelerin yerine kendi kodun gelir. Bu dizide de böyle satırlar göreceksin.

**DENİZ:** Yani tableti olduğu gibi kopyalarsam kapı açılmaz.

**BAYT:** Açılmaz. Derleyici "tür ne?" diye sorar. İskeleti giydirmen gerek.

Deniz, kendi `puan.c` dosyasını hatırlar. Tabletin altında boş bir yuva belirir; yuvada yarım bir satır parlıyor.

> **[BULMACA · boşluk]** Kalıp `tür ad = değer;`. Deniz, kendi `puan` kutusuna bildirirken bir ilk değer vermek istiyor: tamsayı türünde, değeri sıfır.
>
> `___ puan = ___;`
>
> **Çözüm:** `int puan = 0;` Kalıptaki `tür` yerine `int`, `ad` yerine `puan`, `değer` yerine `0` geldi. Bu satırın adı ve ayrıntısı (ilklendirme) Bölüm 4'te, Bellek Sokağı'nda.

Kapı ağır ağır açılır. İçeriden döne döne bir ışık süpürür.

**BAYT:** Yani: kalıp satırı bir şablondur; Türkçe kelimeler yer tutucudur, yerlerine gerçek C gelir.

---

### Sahne 9 · KIYI FENERİ, IŞIK ODASI VE BALKON — İÇ/DIŞ · gece (Giriş · UB)

Işık odası camdan. Dev bir mercek dönüyor; ışığı denize uzun, beyaz bir yol çiziyor. Işığın aydınlattığı yerde su berrak, her dalga net. Işığın bittiği çizginin ötesinde ise yoğun, sütlü bir **Sis**. Ses de orada kesiliyor: dalgaların uğultusu sise varınca boğuluyor.

Deniz balkona çıkar. Rüzgâr yok ama sis kıpırdıyor.

**DENİZ:** Işık neden oraya kadar gidiyor da daha öteye gitmiyor?

**BAYT:** (lambaları 00011000, ciddi) Çünkü fenerin ışığı, standardın söylediği her şey. Işığın düştüğü yerde ne olacağı bellidir: `return 0;` yazarsan program başarıyla biter, `printf` yazdırır. Sis ise standardın **hiçbir şey söylemediği** yer.

**DENİZ:** Hiçbir şey söylemediği ne demek? Yasak mı?

**BAYT:** Daha tuhaf. Yasak olsa derleyici durdururdu. Burada kural yok: ne olacağını standart söylemez. Buna **tanımsız davranış** (undefined behavior) denir, kısaca **UB**. Program çökebilir, yanlış sonuç verebilir ya da "çalışıyor gibi" görünebilir.

> **[BULMACA · çoktan seçmeli]** Bayt, sisin kenarındaki bir şamandırayı gösterir: "Bu şamandıraya UB'nin tanımını asacağız. Hangisi?"
>
> 1. Derleyicinin programı durdurduğu bir hata
> 2. C standardının ne olacağını söylemediği durum: program çökebilir, yanlış sonuç verebilir ya da çalışıyor gibi görünebilir
> 3. Programın her seferinde çöktüğü durum
> 4. Uyarıların kapalı olduğu durum
>
> **Çözüm:** 2. UB'de derleyici seni durdurmak zorunda değildir; sonuç her seferinde aynı da olmayabilir. Çökmek, yanlış sonuç vermek ve doğru görünmek, üçü de mümkündür.

Sisin içinden küçük bir sandal çıkar, ışığın yoluna girer. Sağlam. Sonra bir ikincisi sisin kenarına girer ve bir daha görünmez. Bir üçüncüsü çıkar, ama yelkeni ters takılmış.

**DENİZ:** (uzun bir sessizlikten sonra) Benim `puan` değişkenim. Ona hiçbir değer vermedim. Sonra içine baktım.

**BAYT:** Evet. O kutu daha önce kimin oturduğu bilinmeyen bir ev. Önceki kiracıdan ne kaldıysa o. C kutuyu senin için temizlemez. Böyle bir değeri okumak hata; bazı durumlarda doğrudan Sis'e girmek demek. (Bunun hikâyesi Numaralı Sokak'ta.)

> **[BULMACA · çıktı]** Deniz `puan.c`'yi (Sahne 1'deki hali, `int puan;`) üçüncü kez çalıştırırsa ekranda ne görür?
>
> 1. `0`
> 2. `21845`
> 3. Her seferinde ilk çalıştırmadaki sayı
> 4. Tahmin edilemez: çöp değer okunuyor; standart ne olacağını söylemiyor
>
> **Çözüm:** 4. Değer verilmemiş kutunun içeriği "o kutuda daha önce ne kaldıysa"dır. Bir gün 0 çıkabilir, ertesi gün başka bir sayı. Hangisinin çıkacağına güvenilemez; doğru cevap bir sayı değil, "tahmin edilemez"dir.

**DENİZ:** Peki bir gün `0` çıksa? Tam da istediğim sayı. O zaman çalışıyor sayılır mı?

**BAYT:** (lambaları tek tek söner, sonra yavaşça bir tanesi yanar: 00000001) İşte Sis'in en sinsi numarası bu. Bazen tam istediğin sonucu verir. Ama **çalışıyor gibi görünmek, doğru olduğunu kanıtlamaz.** Yarın, başka bir bilgisayarda, başka bir derleyici ayarıyla aynı program başka bir şey yapabilir.

**DENİZ:** Yani: UB, standardın ne olacağını söylemediği durum. Sonuç doğru çıksa bile bu bir şans; program doğru değil.

---

### Sahne 10 · SİS KIYISI — DIŞ · gece (1.1 · seni korumaz)

Fenerin dibinde, taşlık bir kıyı. Sis birkaç adım ötede, bir duvar gibi duruyor. Sisin içinden ara sıra bir ışık parlıyor: bir sayı. `21845`. Sonra söner. Başka bir yerde: `-1294016`.

**DENİZ:** (sise doğru bir adım) İçeride benim sayılarım var.

**BAYT:** (Deniz'in önüne süzülür, lambaları 10000001: iki kenarda iki uyanık ışık) Girme. Sis kötü biri değil; konuşmaz, kızmaz, seni kandırmaya çalışmaz. (bir an duraksar) Kuralsız, o kadar. İçine giren bazen sağlam çıkar, bazen çıkmaz. Ve hangisinin olacağını kimse sana söyleyemez.

**DENİZ:** Derleyici neden beni durdurmadı? `gcc puan.c -o puan` yazdım, tek kelime etmedi.

**BAYT:** Hatırladın mı, dördüncü sebep: seni korumaz. Senin söylediğini yapar. Ama limanda, her mektubu okuyan bir tercüman var. Kenara küçük notlar yazar. Kimse istemezse notların çoğunu cebinde tutar.

**DENİZ:** Notları nasıl isterim?

**BAYT:** (lambaları 01010101, gizemli bir yanıp sönme) Onu limanda öğrenirsin.

Deniz denize bakar, kendi dosyasını zihninde düzeltir.

```c
#include <stdio.h>

int main(void)
{
    int puan = 0;
    printf("%d\n", puan);
    return 0;
}
```

Sisin kenarındaki iki sayı söner. Fenerin ışığı bir an kıyıyı yalar ve kıyıda tek bir sayı belirir, ışığın içinde, net: `0`. Her bakışta aynı.

**DENİZ:** Yani: kutuya değer vermeden içine bakmak beni Sis'e götürüyor. Değer verirsem ışığın içinde kalıyorum.

---

### Sahne 11 · KIYI FENERİ, BALKON — DIŞ · gece, geç (1.1 · sezon kancası)

Deniz balkonun korkuluğuna (fenerin tek korkuluğu) yaslanır. Uzakta, kıyı boyunca diyarın ışıkları: liman vinçleri, yüksek bir kemer kapı, uzun bir numaralı sokak, renkli tenteli bir çarşı. Daha uzakta, sisin içinde, iki silik köy.

**DENİZ:** Programı düzelttim. Artık eve dönebilir miyim? `return 0;` yazıp çıksam?

**BAYT:** (lambaları 00100100, iki küçük göz gibi) Keşke o kadar kısa olsaydı. `return 0;` gerçekten kapıdan çıkıştır. Ama o kapı, **Main Kapısı**, oradaki kemer. Ve sen şu an kapının yanlış tarafındasın.

**DENİZ:** Yani?

**BAYT:** Bir program evden çıkıp buraya gelirken bir yol izler. Sen o yolu tersinden yürüyeceksin. Önce liman: mektupların çevrildiği yer. Sonra kapı. Sonra bellek evleri, sonra türlerin çarşısı. Her yerde birinin bir sorunu var. Son zamanlarda programlar ortadan kayboluyor; biri bir gün doğru, ertesi gün yanlış sonuç veriyor.

**DENİZ:** Hepsinin izi Sis'e mi çıkıyor?

**BAYT:** Bilmiyorum. (lambaları bir an titrer) Ama sen soru sormayı biliyorsun. Burada en çok ihtiyaç duyulan şey o.

Deniz cebinden defterini çıkarır; ekranın içine düşerken yanında kalan tek şey. Yeni bir sayfaya yazar: *"Sis = UB. Çalışıyor gibi görünmek ≠ doğru."* Kenara bir **?** koymaz.

**DENİZ:** Tamam. Limana.

**BAYT:** (11111111) Limana.

Kamera fenerin ışığından geri çekilir. Sis kıyıya bir adım daha yaklaşmış gibidir. Belki de değildir. Ses kesilir.

---

### Sahne 12 · DENİZ'İN ODASI — İÇ · gece, 03:12 (Giriş · etiket sahnesi)

Boş oda. Sandalye hâlâ hafifçe dönüyor. Ekranda terminal açık; yeni bir satır, kimse yazmadan beliriyor:

```text
$ ./puan
0
```

İmleç yanıp söner. Bir, iki, üç. Dördüncüde, köşede küçük bir sekiz lambalı simge, sanki göz kırpar gibi: **00000001**.

---

### Akılda tut

- C, 1972'de Dennis Ritchie'nin Bell Laboratuvarları'nda UNIX'i yazmak için geliştirdiği dildir; bugün işletim sistemi çekirdeklerinin, gömülü cihazların ve Python gibi dillerin altında durur.
- C'yi özel yapan dört şey: düşük seviyeye yakındır (belleğe ve adreslere doğrudan erişirsin), hızlıdır (önceden makine diline çevrilir, yorumlayıcı yoktur), küçüktür (az kural, gerisi kütüphanelerden) ve seni korumaz (söylediğini yapar, yanlış adrese yazarsan yazar).
- **UB** (tanımsız davranış): standardın ne olacağını söylemediği durum. Program çökebilir, yanlış sonuç verebilir ya da çalışıyor gibi görünebilir. Çalışıyor gibi görünmek doğru olduğunu kanıtlamaz.
- C99, C11, C17, C23 standardın sürümleridir; sayı yılı gösterir. Bu dizi C17'yi temel alır, C23 farklarını ayrıca belirtir.
- Kalıp satırları örnek değil iskelettir: `tür`, `ad`, `değer` gibi Türkçe kelimelerin yerine kendi kodun gelir.

### Sonraki bölümde

Limanda bir posta kutusu, içine atılan bir mektup: `merhaba.c`. Gece boyunca beklenen cevap gelmez; mektup dört istasyondan birinde kaybolmuştur. Bürokrat bir gümrük memuru, tek bir noktalı virgülü affetmeyen bir tercüman, sessiz bir dökümhane ve "bu adreste kimse yok" diyen bir rıhtım işçisi. Deniz, bir hata mesajından o mesajı kimin yazdığını bulmayı öğrenecek. **Bölüm 2 · Dört İstasyon.**
