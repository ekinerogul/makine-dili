## Bölüm 3 · Kapıdaki Yabancı

*Logline:* Deniz'in programı Main Kapısı'na vardığında kapıda iki "gerçek main", bir de adını büyük harfle yazan bir sahtekâr bekliyordur; Deniz kapıyı kimin açabileceğini, programın Kapı Görevlisi'ne hangi sayıyı bıraktığını ve o sayının neden 0 olduğunu çözmek zorundadır.

*Konular:* Bir C programının yapısı: 2.1 `main` · 2.2 `return 0;` · 2.3 Başlık dosyaları ve `#include` · 2.4 Önişlemci yönergeleri · 2.5 Deyimler, noktalı virgül ve bloklar · 2.6 Yorumlar · 2.7 Büyük-küçük harf duyarlılığı

---

### Sahne 1 · MAIN KAPISI — DIŞ · gece (Soğuk açılış)

Rıhtımın bittiği yerde taş bir kemer yükseliyor. Kemerin üstünde, demirden harflerle tek bir kelime: `main`. Kapının önünde ayakta uyuyan bir lamba gibi duran bir figür, KAPI GÖREVLİSİ: uzun paltolu, elinde kalın bir defter, defterin sırtında "Durum Kodları" yazıyor. Kapının rıhtım tarafında RIZA iki adamı kollarından tutuyor. İki adam da aynı lacivert ceketi giymiş; iki yaka kartında da aynı yazı: `main`.

**MAIN (1):** Kapıyı açın. Program benden başlar.

**MAIN (2):** Ondan değil, benden başlar. Ben `b.c`'den geliyorum, belgem tam.

**RIZA:** (yorgun) İkiniz de tamsınız, sorun o zaten. Bu programın iki giriş kapısı olamaz.

Rıza kolundaki rulo kâğıdı açıyor; ışıkta harfler parlıyor:

```
/usr/bin/ld: /tmp/cc3lI48G.o: in function `main':
b.c:(.text+0x0): multiple definition of `main'; /tmp/ccaC37LR.o:a.c:(.text+0x0): first defined here
collect2: error: ld returned 1 exit status
```

Rıhtım yolundan DENİZ ve avucunda BAYT geliyor. Deniz'in elinde mühürlü yeni bir paket: kapıdan geçmek için yazdığı küçük bir program, `kapi`.

**DENİZ:** Bunlar kim? İkiz mi?

**BAYT:** (lambaları hızlı hızlı yanıp sönüyor, `10101010`) İkiz değil, iki ayrı dosyadan gelen iki ayrı `main`. Biri `a.c`'den, öbürü `b.c`'den.

**KAPI GÖREVLİSİ:** (defterini açmadan) Ben bir programı açtığımda tek bir kişiyi çağırırım. Adı listemde yazılı: `main`. İki kişi gelirse kimi çağıracağım?

Tam o sırada rıhtım tarafında üçüncü bir gölge beliriyor. Kartında büyük harfle yazıyor: `Main`. Kibarca şapkasını çıkarıyor.

**MAIN (büyük M):** İyi akşamlar. Kapıyı bana açarsınız herhalde.

Kapı Görevlisi gözlüğünü indiriyor. Bir harfe bakıyor. Uzun uzun.

**[JENERİK]** *Siyah ekranda yeşil bir imleç yanıp sönüyor. Rıhtımın sesleri, vinç gıcırtısı, uzaktan Saat'in derin tık-tık'ı. İmleç dört harf yazıyor: `main`. Sonra parantezler, süslü parantezler. Başlık beliriyor: C: MAKİNENİN DİLİ — Bölüm 3: Kapıdaki Yabancı.*

---

### Sahne 2 · ARŞİV — İÇ · siyah-beyaz (Bir programın son sözü)

Siyah-beyaz görüntüler: dolap büyüklüğünde bilgisayarlar, teleks terminalleri, kâğıt şeritler. Dış ses ARŞİVCİ.

**ARŞİVCİ:** 1970'lerin başı. Bell Laboratuvarları'nda UNIX işletim sistemi büyüyor. 1973 yazında UNIX'in çekirdeği büyük ölçüde C ile yeniden yazılıyor.

**ARŞİVCİ:** UNIX'te programlar küçük ve tek işlidir; biri bitince öbürü başlar. Bu zincirin çalışması için her programın, bittiğinde arkasında küçük bir sayı bırakması gelenek hâline gelir: **çıkış durumu** (exit status). Kabuk (shell), yani komutları çalıştıran program, bu sayıya bakar.

**ARŞİVCİ:** Gelenek şudur: 0, "sorun yok" demektir. Sıfırdan farklı her sayı, "bir şey oldu" demektir. Bugün Linux ve macOS'ta kullandığın terminal, bu geleneği hâlâ taşıyor.

Görüntü değişiyor: 1978, beyaz kapaklı ince bir kitap. Kapakta büyük bir mavi "C".

**ARŞİVCİ:** 1978'de Brian Kernighan ve Dennis Ritchie'nin *The C Programming Language* kitabı yayımlanır; programcılar ona yazarlarının baş harfleriyle, K&R der. Kitabın ilk programı ekrana "hello, world" yazar. O yıllarda `main` başına `int` yazılmadan, sonuna `return` konmadan yazılabiliyordu; yazılmayan türün `int` olduğu varsayılırdı.

**ARŞİVCİ:** 1989'da ANSI, 1990'da ISO, C'yi standartlaştırır. 1999'daki C99 iki şeyi değiştirir: türü yazmadan bildirim yapmak artık kabul edilmez; ve yalnızca `main` için bir ayrıcalık eklenir: `main`'in sonuna `return` yazılmazsa `return 0;` varsayılır.

---

### Sahne 3 · ARŞİV — İÇ · siyah-beyaz (İki çizginin dönüşü)

Kâğıt şeritler, delikli kartlar. Ekranda iki çizgi ve bir yıldız: `/*`.

**ARŞİVCİ:** C'nin atası B dilinde yorumlar `/*` ile açılıp `*/` ile kapanırdı. C bunu aynen aldı.

**ARŞİVCİ:** B'nin de atası olan BCPL'de ise satır sonuna kadar süren `//` yorumu vardı. C onu almadı. Yıllar sonra C++ bu iki çizgiyi geri getirdi; C de 1999'da, C99 standardıyla, `//`'yi resmen kabul etti.

Görüntü renklenip limana dönüyor.

**ARŞİVCİ:** Yani bu gece Deniz'in göreceği kuralların bir kısmı 1970'lerden, bir kısmı 1999'dan kalma. Kapı eski. Kilidi yeni.

---

### Sahne 4 · MAIN KAPISI — DIŞ · gece (Perde 1: Tek kapı, tek anahtar)

Kapının önü. Rıza iki `main`'i hâlâ tutuyor. Kapı Görevlisi defterini açıyor.

**DENİZ:** Ben anlamadım. İkisi de doğru yazılmış. İkisi de `int main(void)`. Sorun ne?

**KAPI GÖREVLİSİ:** Bir programı çalıştırdığımda ilk olarak `main`'i çağırırım. Programın **giriş noktası** (entry point) odur. Bir programda tam olarak bir tane olur.

**BAYT:** Bir binanın iki ana girişi olabilir ama bir programın olamaz. Kapı Görevlisi "ilk adımı kim atacak?" diye sorduğunda tek bir cevap duymalı.

**DENİZ:** Peki bu kavgayı neden Rıza tutuyor? Dilek'e falan sormadılar mı?

**RIZA:** Dilek her dosyayı ayrı ayrı çevirdi. `a.c` kendi içinde tertemiz, `b.c` de öyle. İkisini ilk kez yan yana koyan benim. Aynı ad iki kere çıkınca ben durdum.

Deniz Rıza'nın rulosuna bakıyor; "multiple definition of `main`" satırını parmağıyla takip ediyor.

> **[BULMACA · coktan]** Kapı Görevlisi soruyor: "Bu iki `main` kavgasını hangi istasyon yakaladı?"
> a) Kâzım (önişleme) · b) Dilek (derleme) · c) Rıza (bağlama) · d) Kapı Görevlisi (çalışma anında)
> **Çözüm:** c. Her `.c` dosyası ayrı ayrı derlenir ve her biri kendi içinde geçerlidir. İki `main`'in çakıştığı ancak parçalar birleştirilirken görülür. "multiple definition" bağlayıcının (linker, `ld`) cümlesidir; programın kendisi hiç oluşmaz, bu yüzden Kapı Görevlisi'ne kadar gelemez. (d'yi seçen Deniz'e Bayt: "Mantıklı bir düşünce; ama dosya hiç üretilmedi ki kapıya gelsin.")

**DENİZ:** Yani: bir programda bir tane `main` olur, çünkü işletim sistemi programı açınca tek bir yerden başlar. İki tane varsa bağlayıcı hangisinin başlangıç olduğunu seçemez ve program hiç oluşmaz.

**RIZA:** (iki `main`'i bırakıyor; ikisi de sisin içinde soluklaşıp kayboluyor) Biriniz başka bir projede buluşursunuz.

---

### Sahne 5 · MAIN KAPISI — DIŞ · gece (Büyük harfli adam)

Kibar adam, `Main`, hâlâ bekliyor. Kapı Görevlisi listesini çeviriyor.

**MAIN (büyük M):** Sorun yok, değil mi? Ben tekim.

**KAPI GÖREVLİSİ:** Tek olabilirsin. Ama listede senin adın yok.

**DENİZ:** Nasıl yok? Adı Main. Liste main diyor. Aynı kelime.

**BAYT:** (lambalar `00000001`, utanmış gibi; sonra toparlanıyor) Senin için aynı kelime. C için değil. C **büyük-küçük harfe duyarlıdır** (case-sensitive). `main` ile `Main` iki ayrı ad, `printf` ile `Printf` de öyle.

Rıza yeni bir rulo uzatıyor. Deniz'in programına çok benzeyen bir dosyadan:

```c
#include <stdio.h>

int Main(void)
{
    printf("Kapiyi acin.\n");
    return 0;
}
```

```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/13/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status
```

**DENİZ:** Dur. "In function `_start`". `_start` kim?

**KAPI GÖREVLİSİ:** Yardımcım. İleriki bir konudan bir ayrıntı, ama sorduğun için: programı açtığımda önce `_start` adlı küçük bir başlangıç kodu çalışır, o da `main`'i çağırır. Bağlayıcı `_start`'ın elindeki listeye bakıyor, `main` adında kimseyi bulamıyor.

**RIZA:** "undefined reference" benim cümlem. Bulamadım demek.

**DENİZ:** Peki derleyici niye bir şey demedi? Dilek her şeye karışır.

**BAYT:** Çünkü `Main` diye bir fonksiyon yazmak serbest. Dilek'e göre bu kurallara uygun, sıradan bir fonksiyon. Sorun, programda başlangıç noktası olan `main`'in hiç olmaması. Onu ancak bağlama anlar.

> **[BULMACA · hata]** Rıza'nın rulosundaki dosyada hangi satır sorunlu, neden?
> ```c
> #include <stdio.h>
>
> int Main(void)
> {
>     printf("Kapiyi acin.\n");
>     return 0;
> }
> ```
> **Çözüm:** 3. satır. `Main` büyük harfle yazılmış; C büyük-küçük harfe duyarlı olduğu için bu `main` değildir. Programda `main` olmadığından bağlayıcı "undefined reference to `main`" der. Anahtar kelimeler ve standart fonksiyonlar hep küçük harflidir.

**DENİZ:** Yani: C harfleri tek tek okur. `Main`, `main`'in kardeşi bile değil, başka biri.

`Main` şapkasını takıyor, dönüp sise yürüyor. Kapının yanındaki demir harfler bir an titriyor: `main`.

---

### Sahne 6 · MAIN KAPISI — İÇ · gece (Kapı formu)

Kapı Görevlisi'nin kulübesi. Duvarda bir form asılı. Deniz kendi paketini, `kapi`'yı masaya koyuyor. Kapı Görevlisi formu okuyor.

**KAPI GÖREVLİSİ:** `int main(void)`. Güzel. Formun üç kutusu var. Birincisi: dönüşte ne bırakacaksın? `int`, yani bir tamsayı. İkincisi: adın? `main`. Üçüncüsü: yanında ne getiriyorsun? `void`. Hiçbir şey.

**DENİZ:** Örneklerde hep `int main()` görüyorum. Parantez boş. O da "hiçbir şey" değil mi?

**BAYT:** Yakın, ama aynı değil. C17'ye kadar boş parantez "hiçbir şey" değil, "**belirtilmemiş**" demek. Yani form boş bırakılmış. Kontrol eden yok.

Bayt lambalarıyla küçük bir gösteri yapıyor: Deniz'in önünde hayalî bir ekran beliriyor.

```c
#include <stdio.h>

int selam()
{
    return 7;
}

int main(void)
{
    printf("%d\n", selam(1, 2, 3));
    return 0;
}
```

**BAYT:** `selam` boş parantezle yazılmış ama ben ona üç şey uzatıyorum. `gcc -std=c17 -Wall -Wextra` ile derle bakalım.

Ekran sessiz. Ne hata, ne uyarı. Deniz kaşlarını çatıyor.

**DENİZ:** Hiçbir şey demedi.

**BAYT:** İşte o. Boş parantez "kontrol etme" demek. Ve parametre sayısı tutmayan böyle bir çağrının ne yapacağını standart söylemiyor.

Pencerenin dışında, uzakta, Sis bir parmak boyu kıyıya yaklaşıyor. Konuşmuyor. Bekliyor.

**DENİZ:** (fısıltıyla) Sis.

**BAYT:** Şimdi `(void)` yazalım.

```
void.c: In function 'main':
void.c:10:20: error: too many arguments to function 'selam'
   10 |     printf("%d\n", selam(1, 2, 3));
      |                    ^~~~~
void.c:3:5: note: declared here
    3 | int selam(void)
      |     ^~~~~
```

**BAYT:** `(void)` diyor ki: "hiç parametre yok." Artık Dilek kontrol edebiliyor, kapıyı Sis'e açmadan kapatıyor. C23'ten itibaren boş parantez de aynı anlama geliyor; ama sen C17 öğreniyorsun, `(void)` daha doğru.

**DENİZ:** Peki `main` hiç dışarıdan bir şey almaz mı?

**KAPI GÖREVLİSİ:** Alabilir. Komut satırından bilgi alan bir ikinci biçimi var: `int main(int argc, char *argv[])`. Ama o yıldızlı şeyler işaretçi. Onlara geldiğinde anlatırım.

**DENİZ:** Yani: `int main(void)` kalıbında `int` işletim sistemine bir tamsayı döndüreceğimi, `(void)` dışarıdan hiçbir şey almadığımı söylüyor. `()` C17'de "belirtilmemiş" demek, derleyici kontrol yapmıyor.

---

### Sahne 7 · İŞLEMCİ — İÇ · gece (Perde 2: Kapı açılıyor)

Kapı Görevlisi mührü kırıyor. Kemer aydınlanıyor, kapının arkasında dev bir salon: SAAT. Kubbeye kadar yükselen, yüzü görünmeyen bir dev; göğsünde ritmik bir ışık. Kapı Görevlisi bir ad söylüyor: "main". Saat'in ışığı hızlanıyor; salon, saniyede milyarlarca minik tıkırtıyla doluyor.

Deniz'in yazdığı satırlar havada tek tek parlıyor, biri bitince öbürü:

```c
#include <stdio.h>

int main(void)
{
    printf("Kapidan gectim.\n");
    return 0;
}
```

Duvara yazı düşüyor: `Kapidan gectim.` Sonra Saat'in ışığı söner gibi yavaşlıyor. `return 0;` satırı, avuç içi kadar parlak bir jetona dönüşüp Kapı Görevlisi'nin önündeki küçük kutuya düşüyor. Tık.

**KAPI GÖREVLİSİ:** (defterine yazıyor) `kapi`. Durum: 0.

**DENİZ:** O jeton ne?

**BAYT:** `return`, fonksiyonu bitirir ve bir değer geri verir. `main`'den dönen değer, Kapı Görevlisi'ne, yani işletim sistemine bırakılır. Buna **durum kodu** (exit code) de denir. Görmek ister misin?

Deniz'in önünde bir terminal açılıyor. Bayt fısıldıyor: "Son çalışan programın durum kodunu `echo $?` gösterir."

```
$ ./kapi
Kapidan gectim.
$ echo $?
0
```

---

### Sahne 8 · MAIN KAPISI — İÇ · gece (Neden sıfır?)

Kulübe. Deniz jetonu eline alıp çeviriyor. Bir yüzünde 0.

**DENİZ:** Dur. Bende bir şey ters dönüyor. Sıfır başarı mı? Sıfır "hiç" demek değil mi? Hiç başarı yok gibi duruyor.

**KAPI GÖREVLİSİ:** Güzel soru. Ben bu jetona "kazandın mı?" diye bakmıyorum. "**Ne kadar sorun var?**" diye bakıyorum.

**BAYT:** Bir işin yolunda gitmesinin tek bir yolu var: hiçbir şey ters gitmemesi. Ters gitmesinin ise yüz yolu var: dosya yok, izin yok, bellek bitti... Tek iyi haber için tek bir sayı ayrılmış: 0. Geri kalan bütün sayılar, farklı kötü haberleri anlatmak için boşta.

**DENİZ:** Yani 0 "sorun sayısı sıfır" gibi.

**KAPI GÖREVLİSİ:** Tam olarak. Program 1 döndürürse "bir sorun oldu" anlarım. Genelde 1 kullanılır; bazı programlar farklı sorunlara farklı sayılar verir.

**DENİZ:** Ama başka yerde 0... (duruyor) Neyse, onu sonra soracağım.

**BAYT:** (lambalar `00001111`, sır saklar gibi) O başka bir kapının meselesi. Sezon 2'de oraya da gideceğiz. Bu kapıda 0 bir evet-hayır değil; bir sayım.

```
$ ./bir
Bir sorun var.
$ echo $?
1
```

**KAPI GÖREVLİSİ:** Bir şey daha. `0` ve `1` yazmak yerine okunaklı adlar da var. `<stdlib.h>` getirirsen sana iki etiket verir: `EXIT_SUCCESS` ve `EXIT_FAILURE`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    printf("Okunakli ret.\n");
    return EXIT_FAILURE;
}
```

```
$ ./exitf
Okunakli ret.
$ echo $?
1
```

**DENİZ:** Yani: `main` 0 döndürürse "başarıyla bitti", 0'dan farklı bir şey (genelde 1) döndürürse "bir sorun oldu" demek. Bu bir doğru-yanlış cevabı değil, sorun bildirimi.

---

### Sahne 9 · MAIN KAPISI — İÇ · gece (Tek baytlık kutu)

Kapı Görevlisi jeton kutusunu Deniz'e gösteriyor. Kutunun üstünde sekiz minik pencere var. Bayt kutunun üstüne çıkıp kendini aynaya bakar gibi inceliyor.

**BAYT:** Bu kutu... bana benziyor.

**KAPI GÖREVLİSİ:** İleriki bir konudan bir ayrıntı: Linux'ta ve macOS'ta kabuk durum kodunun yalnızca son 8 bitini görür. Kutum tek bayt. 0'dan 255'e kadar.

**DENİZ:** Ya 256 döndürürsem?

**KAPI GÖREVLİSİ:** Sekiz pencereye sığmaz. Taşan kısım kutuya girmez; kutuda 0 kalır.

```
$ ./r256
$ echo $?
0
```

**DENİZ:** Bu tehlikeli. 256 bir sorundu ama kutuda "sorun yok" yazıyor.

**BAYT:** Bu yüzden durum kodlarını küçük tut. Genelde 0 ve 1 yeter.

> **[BULMACA · bit]** Bir program `return 42;` ile bitti. Kapı Görevlisi'nin tek baytlık kutusunda hangi lambalar yanar? Bayt'ın lambalarını 42'yi gösterecek şekilde yak. (Başlangıç: hepsi sönük.)
> **Çözüm:** `00101010` (32 + 8 + 2 = 42). Terminalde `echo $?` de 42 gösterir:
> ```
> $ ./r42
> $ echo $?
> 42
> ```

**DENİZ:** Yani: durum kodu, Kapı Görevlisi'nin defterine geçen küçük bir sayı. Linux'ta tek bir bayta sığması gerekiyor.

---

### Sahne 10 · İŞLEMCİ — İÇ · gece (Unutulan son söz)

Saat'in salonu. İkinci bir paket gelmiş; Deniz'in yazdığı bir deneme. Satırlar havada parlıyor, son satırdan sonra hiçbir jeton düşmüyor.

```c
#include <stdio.h>

int main(void)
{
    printf("return yazmadim.\n");
}
```

**DENİZ:** `return` yok. Kutuya ne düşecek? Belki hiçbir şey. Belki çöp.

> **[BULMACA · cikti]** Bu program `gcc -std=c17 -Wall -Wextra` ile derlenip çalıştırılınca, ardından `echo $?` yazılınca terminalde ne görünür?
> a) `return yazmadim.` ve ardından tahmin edilemeyen bir sayı · b) `return yazmadim.` ve ardından `0` · c) Derlenmez: "expected return" hatası · d) `return yazmadim.` ve ardından `1`
> **Çözüm:** b. C99'dan beri **yalnızca `main` için** özel bir kural var: `main`'in sonuna `return` yazmazsan derleyici `return 0;` varsayar. Gerçek çıktı:
> ```
> $ ./noret
> return yazmadim.
> $ echo $?
> 0
> ```

Jeton düşüyor. Tık. Üstünde 0.

**DENİZ:** Peki bu kural her fonksiyonda geçerli mi?

**BAYT:** Hayır. Bu bir `main` ayrıcalığı. Başka bir `int` fonksiyonda `return`'ü unutursan hatalı sonuç alırsın. Bak, Dilek bile yüzünü buruşturuyor:

```c
#include <stdio.h>

int yedi(void)
{
    printf("Yedi hesaplandi.\n");
}

int main(void)
{
    printf("%d\n", yedi());
    return 0;
}
```

```
unut.c: In function 'yedi':
unut.c:6:1: warning: control reaches end of non-void function [-Wreturn-type]
    6 | }
      | ^
```

**BAYT:** "Kontrol, değer döndürmesi gereken bir fonksiyonun sonuna ulaşıyor." `yedi` dönüşte bir sayı vaat etmiş, ama hiçbir şey bırakmadan bitmiş. `main` o boş elden gelen değeri kullanmaya kalkarsa...

Salonun kapısının altından ince bir Sis şeridi süzülüyor.

**DENİZ:** ...Sis.

**BAYT:** Uyarı geldiyse ciddiye al. Birçok tanımsız davranış önce uyarı olarak görünür.

**DENİZ:** Yani: `return` yazılmazsa 0 varsayılması yalnız `main`'e özel. Başka `int` fonksiyonlarda `return`'ü ben yazmalıyım.

---

### Sahne 11 · GÜMRÜK — İÇ · sabaha karşı (Perde 3: Tanıtım kartları)

Deniz ve Bayt, programın nasıl bu kadar düzgün çalıştığını anlamak için limana geri dönüyor. KÂZIM'ın gümrük kulübesi. Duvarlar çekmecelerle kaplı, her çekmecenin üstünde bir etiket: `stdio.h`, `stdlib.h`, `math.h`... Kâzım çay demliyor.

**KÂZIM:** Yine mi siz? Paketiniz gitti ya, kapıdan da geçti, duydum.

**DENİZ:** Geçti, ama bir şeyi anlamadım. `printf`'in kendisi nerede? `#include <stdio.h>` yazınca sen `printf`'i mi getirdin?

**KÂZIM:** (bir çekmeceden kartvizit büyüklüğünde bir kart çıkarıyor) Hayır. Getirdiğim bu: tanıtım kartı. Üstünde adı, ne aldığı, ne döndürdüğü yazar. Gövdesi yok. Gövdesi kütüphanede, Rıza'nın deposunda.

**BAYT:** **Başlık dosyası** (header file, uzantısı `.h`) bu kartların destesi. İçinde fonksiyonların **bildirimleri** (adı, ne aldığı, ne döndürdüğü) var. Fonksiyonun kendisi, yani gövdesi, kütüphanede.

**DENİZ:** Kart neden gerekli? Rıza zaten sonunda bulup bağlıyor.

**KÂZIM:** Dilek'e sor. O metni yukarıdan aşağı okur. Bir adı kullanmadan önce kiminle konuştuğunu bilmek ister.

Sahne kayıyor: tercüme odası, DİLEK masasında. Önünde kartı olmayan bir dosya.

```c
int main(void)
{
    printf("Merhaba\n");
    return 0;
}
```

**DİLEK:** (kırmızı kalemle not düşüyor) Kim bu `printf`? Tanımıyorum. Kaç değer alır, ne döndürür, bilmiyorum. Kontrol edemem.

```
noinc.c: In function 'main':
noinc.c:3:5: warning: implicit declaration of function 'printf' [-Wimplicit-function-declaration]
    3 |     printf("Merhaba\n");
      |     ^~~~~~
noinc.c:1:1: note: include '<stdio.h>' or provide a declaration of 'printf'
  +++ |+#include <stdio.h>
    1 | int main(void)
noinc.c:3:5: warning: incompatible implicit declaration of built-in function 'printf' [-Wbuiltin-declaration-mismatch]
```

**DİLEK:** Bak, notumda bile yazıyor: "`<stdio.h>`'yi ekle." Kart elimde olsaydı doğru sayıda ve doğru türde değer verip vermediğini kontrol edebilirdim.

**DENİZ:** Yani: başlık dosyası bir tanışma. Derleyici bir fonksiyonu çağırmadan önce onu tanımalı; kart bunu sağlıyor, gövde ise kütüphanede kalıyor.

---

### Sahne 12 · GÜMRÜK — İÇ · sabaha karşı (Köşeli mi, tırnaklı mı?)

Kâzım'ın kulübesi. İki kapı var: birinin üstünde `< >` işareti, devlet arşivine açılıyor; diğerinin üstünde `" "`, kulübenin arkasındaki küçük bir odaya: Deniz'in proje klasörüne.

**KÂZIM:** İki türlü sipariş verirsin. `#include <dosya.h>` dersen doğrudan sistemin standart klasörlerine, devlet arşivine giderim. Standart kütüphane oradadır.

**KÂZIM:** `#include "dosya.h"` dersen önce senin klasörüne bakarım. Kendi yazdığın başlıklar içindir.

**DENİZ:** Ya dosya yoksa?

Kâzım omuz silkip bir kâğıt uzatıyor:

```
nof.c:1:10: fatal error: harita.h: No such file or directory
    1 | #include "harita.h"
      |          ^~~~~~~~~~
compilation terminated.
```

**BAYT:** "No such file", önişlemenin cümlesi. Geçen bölümden hatırla: hata mesajı hangi istasyondan geldiğini söyler.

Duvardaki çekmeceler parlıyor. Deniz bir çekmeceyi açıyor, içinde kartlar. Bayt etiketleri okuyor.

> **[BULMACA · eslestir]** Kâzım'ın çekmeceleri karışmış. Her başlık dosyasını içindeki kartla eşleştir.
> `<stdio.h>` ↔ `printf` · `<stdlib.h>` ↔ `EXIT_FAILURE` · `<math.h>` ↔ `sqrt` · `<limits.h>` ↔ `INT_MAX` · `<stdbool.h>` ↔ `bool`
> **Çözüm:** Yukarıdaki gibi. `<stdio.h>` giriş/çıkış, `<stdlib.h>` genel araçlar ve programı sonlandırma, `<math.h>` matematik, `<limits.h>` türlerin sınırları, `<stdbool.h>` `bool`, `true`, `false` içindir. Çekmecelerin üçü daha var: `<string.h>` dize işlemleri (`strlen`), `<ctype.h>` karakter testleri, `<stdint.h>` boyutu kesin türler (`int32_t`).

**DENİZ:** Yani: `< >` sistemin klasörlerinde arar, standart kütüphane için. `" "` önce benim klasörümde arar, kendi başlıklarım için.

---

### Sahne 13 · GÜMRÜK — İÇ · sabah (Noktalı virgül kimin işi?)

Kâzım bir paketi tezgâha koyuyor. Etikette: `#include <stdio.h>;`. Kâzım kaşını kaldırıyor.

**KÂZIM:** Bu sondaki noktalı virgül ne?

**DENİZ:** Her satır `;` ile biter diye öğrendim sanırım.

**KÂZIM:** Her **deyim** biter. Bu bir deyim değil. `#` ile başlayan satırlar **önişlemci yönergeleri** (preprocessor directives). C kodu değil; Dilek'e değil, bana verilen talimatlar. Derlemeden önce ben okurum.

```
nv.c:1:19: warning: extra tokens at end of #include directive
    1 | #include <stdio.h>;
      |                   ^
```

**KÂZIM:** "Yönergenin sonunda fazladan bir şey var." Bu sefer görmezden geldim, ama benim satırlarımın sonuna `;` konmaz. En sık gördüğün iki yönerge `#include` (dosya ekle) ve `#define` (ad tanımla). `#define`'ı başka bir gün anlatırım; uzun hikâye.

**BAYT:** Deyim (statement) bilgisayara verilen tek talimattır; cümlenin sonundaki nokta gibi `;` ile biter. Kâzım'ın satırları cümle değil, kargo talimatı.

**DENİZ:** Yani: `#` satırları derleyiciden önce çalışan talimatlar. Sonlarına `;` konmaz; deyimlerin sonuna konur.

---

### Sahne 14 · TERCÜME ODASI — İÇ · sabah (Tek satırlık program)

Dilek'in masası. Deniz, Python'dan alışkanlıkla kodu titizlikle girintilemiş. Dilek bir sayfa çıkarıyor: aynı program, tek satırda.

```c
#include <stdio.h>
int main(void){printf("Tek satir.\n");return 0;}
```

**DİLEK:** Bunu da çevirdim. Çalışıyor.

```
$ ./tek
Tek satir.
```

**DENİZ:** Girinti hiç yok. Python'da bu çökerdi.

**DİLEK:** Ben boşluklara ve satır sonlarına bakmam. Benim için bir **bloğun** (block) sınırını `{` ve `}` çizer. Fonksiyon gövdesi bir bloktur. Kapanış `}`'den sonra da genelde `;` gelmez.

**BAYT:** Girinti (indentation) insanlar için. Dilek'e göre anlamı yok, ama yarın bu kodu sen okuyacaksın. Okunabilirlik için şart.

**DENİZ:** Yani: Python'da girinti bloğu belirliyor, C'de `{}` belirliyor. Girinti benim gözüm için.

---

### Sahne 15 · GÜMRÜK — İÇ · sabah (Çöp kutusu)

Kâzım'ın tezgâhının yanında büyük bir çöp kutusu. Deniz'in programında el yazısı notlar var. Kâzım paketi açıyor, notları tek tek koparıp kutuya atıyor.

```c
// Kapi Gorevlisi'ne not: her sey yolunda.
int main(void)
{
    /* 0 donduruyoruz, cunku
       0 = sorun yok demek. */
    return 0; // basari
}
```

**DENİZ:** Notlarım! Onları ben yazdım.

**KÂZIM:** Senin için yazdın. Dilek'in işine yaramaz. Bak, ona giden paket bu:

```
int main(void)
{
    return 0;
}
```

*(Bu çıktı gerçek: `gcc -E -P yorum.c`, yani derlemeden önce yalnızca önişleme.)*

**BAYT:** **Yorum** (comment) derleyicinin yok saydığı, insanlar için yazılmış not. İki türü var: `//` satırın sonuna kadar sürer; arşivde gördün, C99 ile geldi. `/* ... */` birden çok satırı kapsayabilir.

Kâzım bir paket daha açıyor. Bu sefer yüzü değişiyor.

> **[BULMACA · hata]** Bu programda Dilek'in durduğu satır hangisi, neden?
> ```c
> #include <stdio.h>
>
> int main(void)
> {
>     /* Dis not
>        /* ic not */
>        burasi artik yorum degil */
>     printf("Merhaba\n");
>     return 0;
> }
> ```
> **Çözüm:** 7. satır. `/* */` iç içe konamaz: Kâzım ilk `*/`'yi görünce yorumu bitirir (6. satırın sonu). "burasi artik yorum degil */" Dilek'e C kodu olarak gider:
> ```
> ic.c:6:8: warning: "/*" within comment [-Wcomment]
> ic.c:7:8: error: unknown type name 'burasi'
> ```

**KÂZIM:** Notun içine not koyma. İlk kapanışı gördüğüm an makası atarım.

**DENİZ:** Peki iyi bir not nasıl olur?

**KÂZIM:** `return 0; // 0 döndür` diye yazma; onu kod zaten söylüyor. **Ne** yaptığını değil, **neden** öyle yaptığını yaz. "0 döndürüyoruz, çünkü kabuk bu programın başarısını kontrol ediyor" gibi.

**DENİZ:** Yani: yorumları önişlemci siler; derleyici hiç görmez. `/* */` iç içe olmaz, ilk `*/` biter. İyi yorum "neden"i anlatır.

---

### Sahne 16 · MAIN KAPISI — DIŞ · gün doğumu (Defterdeki satır)

Deniz ve Bayt kapıya dönüyor. Kapı Görevlisi defterini kapatmak üzere. Deniz son sayfaya göz atıyor, bir satırda duruyor.

Defterde aynı program adı, alt alta, her gece:

```
kiraci   durum: 0
kiraci   durum: 0
kiraci   durum: 112
kiraci   durum: 0
kiraci   durum: 64
```

**DENİZ:** Bu program her gece aynı. Aynı kod. Ama bıraktığı sayı değişiyor.

**KAPI GÖREVLİSİ:** Ben bırakılanı yazarım. Neden değiştiğini bilmem.

**BAYT:** (lambaları yavaşça sönüyor; sonra tek bir lamba kalıyor, titreyen) Bu programın adresi... Bellek Sokağı'nda.

**DENİZ:** Senin sokağın.

**BAYT:** Benim sokağım.

Kapının ötesinde, sokak lambalarının dizildiği uzun bir yokuş. Lambaların arasında ince, alçak bir Sis.

**DENİZ:** O zaman oraya gidiyoruz.

---

### Akılda tut

- Program `main`'den başlar ve bir programda tam olarak bir `main` olur. `int main(void)` en doğru biçim; C17'de `()` "belirtilmemiş" demektir.
- `return 0;` "başarıyla bitti" demektir; 0'dan farklı değer (genelde 1) sorun bildirir. `EXIT_SUCCESS` ve `EXIT_FAILURE` (`<stdlib.h>`) okunaklı alternatiflerdir. `return` yazılmazsa 0 varsayımı yalnızca `main` içindir.
- `#include` derleyiciye fonksiyonları tanıtır: başlık dosyası bildirimleri taşır, gövde kütüphanededir. `< >` sistem klasörleri, `" "` kendi klasörün içindir.
- `#` satırlarının sonuna `;` konmaz; deyimlerin sonuna konur.
- Blokları girinti değil `{}` belirler. Girinti insan içindir.
- Yorumları önişlemci siler; `/* */` iç içe olmaz. C büyük-küçük harfe duyarlıdır: `Main` başka biridir.

### Sonraki bölümde

*Bellek Sokağı. Numaralı kapılar, sekizer lambalı evler. Bayt yıllar sonra evinin önünde duruyor.* "Burada her ev tek bayt." *Bir ailenin dört evi birden kiraladığını, bir evin boş sanılıp içinde önceki kiracının eşyalarının bulunduğunu görüyoruz. Bir kapının altından Sis sızıyor.* "Kimse bu evi temizlememiş, Deniz. C temizlemez."

**Bölüm 4 · Numaralı Sokak**
