## Bölüm 2 · Dört İstasyon

*Deniz eve bir mektup (`merhaba.c`) yollar ama mektup limanda kaybolur; elinde yalnızca iade fişleri vardır ve her fiş, onu yazan istasyonun el yazısını taşır.*

**Konular:** 1.2 Derlenen dil ve yorumlanan dil · 1.3 Derleme süreci: 4 aşama · 1.4 Hata ve uyarı

---

### Sahne 1 · DERLEYİCİ LİMANI — DIŞ · şafak (1.3)

Mor bir şafak. Vinçler, halatlar, yığın yığın sandık. Her sandığın üstünde bir dosya adı: `main.c`, `oyun.c`, `test.c`. Rıhtımda kırmızı, eski usul bir posta kutusu; üstünde pirinç bir levha: **GELEN MEKTUPLAR — `gcc`**.

Deniz, bir sandığın üstüne oturmuş, dizindeki deftere hızlı hızlı yazıyor. Bayt omzunun üstünde süzülüyor.

**BAYT:** Eve haber vermek istiyorsan mektup yaz. Liman her mektubu makinenin anlayacağı dile çevirir; çevrilen mektup çalışınca sesin dışarı ulaşır.

**DENİZ:** Annemler sabah ekranda bir satır görse yeter. "Merhaba, ben iyiyim" gibi.

**BAYT:** (00011010) Yaşını da yaz. Ekranın önünde kimin oturduğunu bilsinler.

Deniz yazar. Uykusuz, aceleyle. Mektup şöyle:

```c
#include <stdoi.h>

#define SELAM "Merhaba, Makine!\n"

/* Ekrana bir selam yazar */
int main(void)
{
    int yas = 26                // 4 baytlık kutu
    printf(SELAM);
    prinf("%d\n", yas);
    return 0;                   // işletim sistemine: başarı
}
```

*(İzleyiciye not: Bu mektupta üç yazım kazası var. Deniz henüz görmüyor. `SELAM`'ın değerinin sonundaki `\n` yeni satırdır; `printf(SELAM)` o metni olduğu gibi yazar.)*

Deniz kâğıdı katlar, posta kutusuna atar. Kutunun içinden çarklar döner, bir zil çalar.

```text
$ gcc merhaba.c -o merhaba
```

Birkaç saniye. Sonra kutunun ağzından tek bir kâğıt fırlar: kırmızı damgalı bir **iade fişi**.

```text
merhaba.c:1:10: fatal error: stdoi.h: No such file or directory
    1 | #include <stdoi.h>
      |          ^~~~~~~~~
compilation terminated.
```

**DENİZ:** Mektubum… nerede? Bu ne demek?

**BAYT:** (lambaları 00000001) Demek ki mektup bir yerde durdurulmuş. Ama iyi haber şu: her istasyon iade fişine kendi el yazısıyla yazar. Fişi okumayı öğrenirsen, mektubun nerede kaybolduğunu bulursun.

**DENİZ:** (fişi ışığa tutarak) O zaman iz sürüyoruz.

---

### Sahne 2 · JENERİK NOTU — İÇ · siyah ekran (1.3)

Siyah ekran. Bir posta zilinin tek vuruşu. **C: Makinenin Dili**. Altında: *Bölüm 2 · Dört İstasyon*. Fonda bir liman: vinç sesi, dalga, uzaktan dev bir saatin tik takı. Ama tik tak çok, çok hızlı; insan kulağının ayırt edemeyeceği kadar.

---

### Sahne 3 · ARŞİV — İÇ · belgesel, 1970'ler ve bugün (1.2 · 1.3)

Siyah-beyaz görüntü. Bir terminalin yeşil harfleri, delikli kâğıt, bir teleks makinesinin tıkırtısı.

**ARŞİVCİ:** (dış ses) İlk UNIX sistemlerinde bir C programını makineye çevirmek tek bir adım değildir. Ayrı ayrı programlar sırayla çalışır: biri `#` satırlarını işler, biri C'yi assembly'ye çevirir, biri assembly'yi makine koduna döker, sonuncusu parçaları birleştirir.

**ARŞİVCİ:** Bugün de durum değişmedi. Sen terminale tek kelime yazarsın: `gcc`. En yaygın derleyicilerden biri gcc, öteki clang. Ama perdenin arkasında `gcc` hâlâ sırayla ayrı programları çağırır. Bugünkü bir Linux bilgisayarda bunların adları `cc1` (önişlemeyi ve derlemeyi birlikte yapar), `as` ve bağlayıcıyı çağıran `collect2`'dir.

Görüntü renklenir: bir dizüstünde Python yazan biri. Kamera ekranın içine dalar; Python kodunun altında başka bir program dönüyor, onun da altında C.

**ARŞİVCİ:** Her dil böyle çalışmaz. Python gibi dillerde kod önceden çevrilmez; bir **yorumlayıcı** (interpreter) programı, kodu çalışırken satır satır okur ve uygular. O yorumlayıcının kendisi de genelde C ile yazılmış, önceden derlenmiş bir programdır.

**DENİZ:** (fısıltıyla) Yani Python koşarken arkasında bir C programı nefes nefese çeviri yapıyor.

**BAYT:** Ve sen C yazınca o arkadaki kişi yok. Çeviri önceden bitmiş oluyor.

---

### Sahne 4 · LİMAN, İKİ TERCÜMAN KULÜBESİ — DIŞ · sabah (1.2)

Rıhtımın girişinde yan yana iki kulübe. Birinin kapısında **KİTAP ÇEVİRMENİ**, ötekinde **SİMULTANE TERCÜMAN** yazıyor. Kitap çevirmeninin kulübesi sessiz, masada kalın, bitmiş, ciltlenmiş bir kitap. Simultane tercümanın kulübesinde kulaklık, mikrofon, kırmızı bir "CANLI" lambası; tercüman bir konuşmayı dinleyip anında çeviriyor, alnında ter.

**DENİZ:** Bunu biliyorum. Bir gece internette okumuştum, derlenen ve yorumlanan dil arasındaki farkı. Çevirmen benzetmesiyle anlatıyordu, çok sevmiştim.

**BAYT:** (10101010) Anlat bakalım. Ben de dinlemek isterim.

**DENİZ:** Derlenen dil, kitap çevirmeni gibi. Kitabın tamamını **önceden**, bir kez çevirir. Ortaya ayrı bir kitap çıkar; okuyucu çevirmeni bir daha görmez bile. Okuması da hızlı olur, çünkü çeviri bitmiş.

**BAYT:** Windows'taki `.exe` dosyaları o bitmiş kitap. Tek başına çalışan bir dosya.

**DENİZ:** Yorumlanan dil simultane tercüman. Konuşma **sırasında**, cümle cümle çevirir. Tercüman orada olmazsa kimse bir şey anlamaz: hem metin hem tercüman lazım. Ve her cümleyi o an çevirdiği için daha yavaş.

**BAYT:** Bir şey eksik. Hatalar.

Deniz düşünür. Kitap çevirmeninin masasında, kenarına kırmızı kalemle not düşülmüş bir sayfa: *"Bu cümle anlamsız, düzeltmeden basmıyorum."*

**DENİZ:** Kitap çevirmeni anlamsız bir cümleyi çeviri sırasında, kitap basılmadan görür. Simultane tercüman ise o cümleye ancak sıra gelince takılır. Konuşmanın ellinci dakikasına kadar her şey yolunda gider.

| | Derlenen (compiled), ör. C | Yorumlanan (interpreted), ör. Python |
|---|---|---|
| Ne zaman çevrilir | Çalıştırmadan önce, bir kez | Çalışırken, satır satır |
| Sonuç | Tek başına çalışan dosya | Kaynak kod + yorumlayıcı gerekir |
| Hata ne zaman görülür | Çoğu derleme sırasında | O satıra gelince |
| Hız | Çok hızlı | Daha yavaş |

> **[BULMACA · çoktan seçmeli]** Bir Python programının 50. satırında yazım hatası var. Program 1. satırdan çalışmaya başlıyor. Hata ne zaman fark edilir?
>
> 1. Program hiç çalışmadan, derleme sırasında
> 2. Çalışma o satıra gelince; ilk 49 satır çalışmış olur
> 3. Hiçbir zaman; yorumlayıcı hataları atlar
> 4. Bilgisayar açılırken
>
> **Çözüm:** 2. Yorumlayıcı kodu çalışırken satır satır çevirir; hataya ancak sırası gelince takılır. C'de ise hataların çoğu derleme sırasında, program daha hiç çalışmadan yakalanır.

**DENİZ:** Yani: C derlenen bir dil. Kaynak kod çalıştırılmadan önce bir kez çevrilir, ortaya tek başına çalışan bir dosya çıkar; hataların çoğu çeviri sırasında görülür.

**BAYT:** Ve senin mektubun o çeviri sırasında bir yerde takıldı. Hadi fişin peşine.

---

### Sahne 5 · GÜMRÜK — İÇ · sabah (1.3 · Önişleme)

Loş bir gümrük binası. Sarı lambalar, uzun tezgâh, arkada tavana kadar raflar; raflarda etiketli koliler: `stdio.h`, `stdlib.h`, `math.h`. Tezgâhın arkasında, gözlüğünü burnunun ucuna indirmiş, kollukları takılı bir memur: **KÂZIM**. Masasında üç damga: KOPYALANDI, DEĞİŞTİRİLDİ, İMHA.

**KÂZIM:** (başını kaldırmadan) Sıra numarası?

**DENİZ:** Sıra yok ki, kimse yok.

**KÂZIM:** Usul usuldür. (bir numara koparır, verir: 1) Buyurun, bir numara. Ben **önişlemciyim** (preprocessor). Mektubun limana girdiği ilk yer burası. Yönetmelik madde bir: `#` ile başlayan her satır benim işim.

Deniz iade fişini uzatır. Kâzım fişi okur, rafa döner, `s` harfli bölümü parmağıyla tarar.

**KÂZIM:** `stdoi.h`. Böyle bir koli yok efendim. `stdio.h` var. Standart giriş-çıkış: standard input/output. Sizinki harf değiştirmiş.

**DENİZ:** (yüzünü kapatarak) `io` yerine `oi` yazmışım.

**KÂZIM:** Olur, olur. Gece yazılan mektupların yarısı bana takılır. İstediğiniz koliyi bulamayınca durmak zorundayım: "No such file or directory", yani "böyle bir dosya ya da klasör yok". Bu cümleyi bir fişte görürseniz, doğrudan buraya gelin. Ben yazmışımdır.

> **[BULMACA · hatalı satır]** Kâzım, Deniz'in mektubunu tezgâha serer. Hangi satır gümrükte takıldı ve neden?
>
> ```c
> #include <stdoi.h>
>
> #define SELAM "Merhaba, Makine!\n"
> ```
>
> 1. 1. satır: `stdoi.h` diye bir başlık dosyası yok; önişlemci kopyalayacak dosyayı bulamıyor
> 2. 1. satır: `#include` satırının sonunda `;` eksik
> 3. 3. satır: `#define` adları küçük harfle yazılmalı
> 4. 3. satır: metin tek tırnakla yazılmalı
>
> **Çözüm:** 1. `#include` satırı önişlemciye "bu dosyanın içeriğini buraya kopyala" der; dosya yoksa önişleme durur. `#` satırlarının sonuna `;` konmaz (onlar C deyimi değil, önişlemci talimatıdır); `BUYUK_HARF` ise `#define` adları için gelenektir.

Deniz düzeltir: `#include <stdio.h>`. Kâzım işini anlatarak mektubu işler. Her hareketinde bir damga sesi.

**KÂZIM:** Madde bir: `#include <stdio.h>`. (rafa gider, `stdio.h` kolisini açar, içindekini mektubun başına olduğu gibi kopyalar) Kopyalandı. (*güm*)

Mektup uzar, uzar; tezgâhtan taşar, yere dökülür, kapıya kadar kâğıt.

**KÂZIM:** Madde iki: `#define SELAM`. Mektupta `SELAM` yazan her yere, değerini koyarım: `"Merhaba, Makine!\n"`. Değiştirildi. (*güm*)

**KÂZIM:** Madde üç: yorumlar. "Ekrana bir selam yazar", "4 baytlık kutu"… Bunlar insanlar için. Makineye gitmez. (notları koparır, çöp kutusuna atar) İmha. (*güm*)

**DENİZ:** (çöpe bakarak, biraz kırgın) Ama onları özenle yazmıştım.

**KÂZIM:** Dosyanızda duruyorlar hanımefendi. Ben yalnız buradan geçen kopyayı temizliyorum.

Kâzım, kâğıt yığınının en sonunu gösterir: Deniz'in kendi satırları, artık başında yüzlerce satırlık bir kopyayla.

```text
$ gcc -E merhaba.c
# 1 "merhaba.c"
# 1 "/usr/include/stdio.h" 1 3 4
… stdio.h ve onun eklediği başlıklar: yüzlerce satır …
extern int printf (const char *__restrict __format, ...);
extern int puts (const char *__s);
…
# 6 "merhaba.c"
int main(void)
{
    int yas = 26;
    printf("Merhaba, Makine!\n");
    printf("%d\n", yas);
    return 0;
}
```

**BAYT:** (lambaları 11001110) On iki satırlık mektubun sekiz yüz yirmi beş satır olmuş.

**DENİZ:** Ve hâlâ C. Assembly falan değil. `SELAM` gitmiş, yerinde metnin kendisi var; yorumlar yok.

**KÂZIM:** Ben tercüman değilim, hanımefendi. Ben kopyalarım, değiştiririm, temizlerim. Tercüme bir üst katta.

**DENİZ:** Yani: önişleme ilk aşama. `#` satırları işlenir: `#include`'daki dosyanın içeriği oraya kopyalanır, `#define` adları değerleriyle değiştirilir, yorumlar silinir. Sonuç hâlâ C kodu, yalnızca çok daha uzun. "No such file" görürsem önişlemeye bakarım.

---

### Sahne 6 · LİMAN, POSTA KUTUSU — DIŞ · sabah (1.3 · hata mesajından istasyon)

Deniz mektubu yeniden atar. Zil. Bekleyiş. Yine bir fiş, bu sefer mavi damgalı.

```text
merhaba.c: In function 'main':
merhaba.c:9:5: error: expected ',' or ';' before 'printf'
    9 |     printf(SELAM);
      |     ^~~~~~
```

*(Fişin altında küçük, sarı bir not daha var: `warning: implicit declaration of function 'prinf'`. Deniz önce kırmızı damgaya bakıyor; sarıya sonra dönecek.)*

**DENİZ:** Bu sefer Kâzım değil. Ondan geçmiş. "No such file" yazmıyor.

**BAYT:** Kimin el yazısı peki?

**DENİZ:** "expected ';'"… Dilbilgisi şikâyeti. Bir cümlenin noktası eksik der gibi. Bu bir tercümanın cümlesi.

**BAYT:** (11111111) Bir üst kat.

**DENİZ:** Yani: hata mesajının kelimeleri hangi istasyondan geldiğini söylüyor. "expected ;" derleme aşamasından gelir.

---

### Sahne 7 · TERCÜME ODASI — İÇ · öğle (1.3 · Derleme)

Yüksek tavanlı, kütüphane gibi bir oda. Duvarlar boyunca sözlükler. Ortada geniş bir masa; masanın bir yanında C metni, öbür yanında, satır satır, kısa ve kesik komutlar. Masada oturan kadın kalemini bırakmadan başını kaldırır: **DİLEK**. Kırmızı kalem kulağının arkasında, bir kalemi de elinde.

**DİLEK:** (sakin, net) Fişini ben yazdım. Otur.

**DENİZ:** Mektubumda ne yanlış?

**DİLEK:** Sekizinci satır. `int yas = 26` yazmışsın. Sonunda noktalı virgül yok. C'de her deyim `;` ile biter. Ben cümlenin bittiğini bilemedim; bir sonraki kelimeye, `printf`'e gelince anladım ki bir şey eksik.

**DENİZ:** Ama fiş dokuzuncu satırı gösteriyor.

**DİLEK:** Çünkü fark ettiğim yer orası. Hatanın kendisi bazen bir önceki satırdadır. Fişteki satır numarası nereden **bakmaya başlayacağını** söyler, her zaman hatanın tam yerini değil.

Deniz düzeltir: `int yas = 26;`. Dilek kâğıdı alır ve çevirmeye başlar. Kaleminin her hareketinde masanın öbür yanına bir komut düşer.

**DİLEK:** Ben **derleyiciyim** (compiler). Önişlenmiş C kodunu **assembly**'ye çeviririm. Assembly, işlemcinin komutlarının insanın okuyabileceği yazımıdır. Bak:

```text
$ gcc -S merhaba.c
main:
	pushq	%rbp
	movq	%rsp, %rbp
	subq	$16, %rsp         # yerel değişkenlere yer aç
	movl	$26, -4(%rbp)     # int yas = 26 → 4 bayta 26 yaz
	leaq	.LC0(%rip), %rax  # "Merhaba, Makine!" metninin adresi
	movq	%rax, %rdi
	call	puts@PLT          # printf(SELAM) → puts oldu
	movl	-4(%rbp), %eax    # yas kutusunu oku
	…
	call	printf@PLT
	movl	$0, %eax          # return 0
	leave
	ret
```

**DENİZ:** `int yas = 26` artık "dört bayta 26 yaz" olmuş. `movl $26`.

**DENİZ:** Dur. Ben `printf` yazdım, burada `puts` yazıyor.

**DİLEK:** (gözlerinde küçük bir gülümseme) Senin `printf(SELAM)`'in içinde yüzde işareti yoktu; yalnızca düz bir metin yazıp satır atlıyordu. Aynı işi yapan daha hafif bir kardeşi var: `puts`. Anlamı değiştirmeden, daha kısa yolu seçtim. Çevirmen her kelimeyi kelimesi kelimesine çevirmez; anlamı korur.

**BAYT:** (fısıltıyla Deniz'e, 00100100) Sana söylemiyor ama bunu yaptığı için gizlice gurur duyuyor.

**DİLEK:** Bir not daha. Bu, x86-64 işlemciler için bir çeviri. Senin Mac'in başka bir aileden, ARM'dan bir işlemci kullanıyor; orada komutların adları farklı görünür. Ayrıca Mac'te `gcc` yazınca çoğu zaman aslında clang çalışır; fişlerin kelimeleri biraz değişir. Ama istasyonlar aynıdır, sıra aynıdır. (Assembly'nin ayrıntıları kitapta ileride, "C'den transistöre" kısmında.)

**DENİZ:** Yani: derleme ikinci aşama. C kodu assembly'ye çevrilir. Unutulan `;` gibi sözdizimi hataları burada yakalanır.

---

### Sahne 8 · DÖKÜMHANE — İÇ · öğleden sonra (1.3 · Birleştirme)

Turuncu bir sıcaklık. Kocaman bir dökümhane: assembly satırları bir bant üzerinde gelir, kalıplara dökülür, kalıplardan sıcak, parlak baytlar çıkar. Burada kimse konuşmaz. Yalnız ocakların uğultusu, kalıp kapaklarının metal sesi, soğuyan metalin çıtırtısı. Her bayt dökülürken, Bayt'ın lambaları istemsizce onunla birlikte yanıp söner.

**BAYT:** (duygulu, 11111111) Burası… benim gibilerin doğduğu yer.

**DENİZ:** Kim çalışıyor burada? Kimseyi göremiyorum.

**BAYT:** Burada çevirmen yok, bürokrat yok. **Birleştirici** (assembler) var; konuşmaz, döker. Assembly'deki her komutun makine kodunda tam bir karşılığı vardır. Dökümhane o karşılıkları kalıba döküp çıkarır: işlemcinin gerçekten çalıştırdığı 0 ve 1'ler. Buna **makine kodu** (machine code) denir. Sonuç bir **nesne dosyası** (object file): `merhaba.o`.

Bandın ucunda bir tabela yanıp söner: döküm raporu.

```text
$ gcc -c merhaba.c
$ objdump -d merhaba.o
0000000000000000 <main>:
   4:  55                     push   %rbp
   5:  48 89 e5               mov    %rsp,%rbp
   8:  48 83 ec 10            sub    $0x10,%rsp
   c:  c7 45 fc 1a 00 00 00   movl   $0x1a,-0x4(%rbp)
  1d:  e8 00 00 00 00         call   …    ← puts'un adresi: boş
  36:  e8 00 00 00 00         call   …    ← printf'in adresi: boş
  41:  c3                     ret
```

**DENİZ:** `c7 45 fc 1a 00 00 00`. Bu, "yas kutusuna 26 yaz" mı?

**BAYT:** Ta kendisi. Bu sayılar onaltılık (hexadecimal) yazılmış; her çift bir bayt. `1a` onaltılıkta 26 demek. Onaltılık ileriki bir konu, ama baytın kendisini şimdi görebilirsin. Benim lambalarımda.

> **[BULMACA · bit]** Dökümhaneden yeni çıkan bayt hâlâ sıcak. Bayt, lambalarını o baytın değerine ayarlamak istiyor: Deniz'in yaşı, **26**. Lambaları yak.
>
> **Çözüm:** `00011010`. Sağdan değerler 1, 2, 4, 8, 16…: 16 + 8 + 2 = 26. Dökümhanedeki `1a` baytı bellekte tam olarak bu sekiz lambadır.

**BAYT:** (00011010, sonra bir anlığına 11111111) Mektubundaki 26, artık benim gibi bir bayt.

**DENİZ:** Peki şu `00 00 00 00`'lar? `call` satırlarının yanında.

**BAYT:** İşte dökümhanenin bilmediği şey. Mektubun "`printf`'i çağır" diyor, ama `printf`'in kendisi senin mektubunda yok. Nerede olduğunu kimse buraya söylemedi. Adresin yerine sıfır döküp bir etiket asıyorlar: "Sonra doldurulacak."

Tabelanın altında küçük bir etiket listesi:

```text
$ nm merhaba.o
0000000000000000 T main     ← T: burada tanımlı
                 U printf   ← U: tanımsız, başka yerden gelecek
                 U puts
```

**DENİZ:** Yani: birleştirme üçüncü aşama. Assembly, işlemcinin çalıştırdığı 0 ve 1'lere, makine koduna dökülür; sonuç `.o` uzantılı bir nesne dosyası. Ama `printf` gibi hazır fonksiyonların adresi hâlâ boş.

---

### Sahne 9 · RIHTIM — DIŞ · akşamüstü (1.3 · Bağlama)

Deniz mektubu bir kez daha gönderir ve bu sefer peşinden koşar. Gümrükten geçer (*güm, güm, güm*), tercüme odasından geçer, dökümhaneden geçer. Rıhtıma vardığında üçüncü fiş havada süzülüp önüne düşer. Fişe bir de sarı bir not iğnelenmiş.

```text
merhaba.c:10:5: warning: implicit declaration of function 'prinf';
                did you mean 'printf'?
/usr/bin/ld: /tmp/ccUJzmfE.o: in function `main':
merhaba.c:(.text+0x37): undefined reference to `prinf'
collect2: error: ld returned 1 exit status
```

Rıhtımda, devasa bir vincin dibinde, kolları kirli, iri bir adam bir sandığın kapağını kapatıyor: **RIZA**. Kenardaki raflarda, numaralı çekmecelerde hazır parçalar: `printf`, `puts`, `strlen`… Rafın üstünde tabela: **C KÜTÜPHANESİ (libc)**.

**RIZA:** (Deniz'i görünce, rahat) Ha, sen misin "prinf" diye birini arayan? Kızım, bütün rafları üç kere taradım. Öyle bir parça yok.

**DENİZ:** (fişe bakar, sonra mektubuna) `prinf`. Bir `t` eksik.

**RIZA:** Ben **bağlayıcıyım** (linker). Dökümhaneden gelen nesne dosyasında boş bırakılmış adresler olur. Ben o boşlukları kütüphanedeki gerçek parçalarla doldururum. Bulamazsam fişe şunu yazarım: **undefined reference**, yani **tanımsız başvuru**. "Bu ada bir yerde başvurmuşsun, ama tanımı hiçbir yerde yok."

**DENİZ:** `ld` ne peki? `collect2` ne?

**RIZA:** `collect2` beni çağıran ustabaşı. `ld` benim. Fişin sonunda `ld returned 1` görürsen, imza benimdir.

**BAYT:** (sarı notu gösterir, 00011000) Peki bu not? "warning", "did you mean 'printf'?"

**DENİZ:** Bu Dilek'in kalemi. Kırmızı kalem değil, sarı not. O daha üst katta fark etmiş: "Böyle bir fonksiyonu tanımıyorum, `printf` mi demek istedin?" diye sormuş. Ama durdurmamış, mektubu geçirmiş.

**RIZA:** Geçirmiş, ben de çakıldım. (omuz silker) Not okunsaydı ben hiç uğraşmayacaktım.

Deniz düzeltir: `printf("%d\n", yas);`. Mektubun son hali artık şöyle:

```c
#include <stdio.h>

#define SELAM "Merhaba, Makine!\n"

/* Ekrana bir selam yazar */
int main(void)
{
    int yas = 26;               // 4 baytlık kutu
    printf(SELAM);
    printf("%d\n", yas);
    return 0;                   // işletim sistemine: başarı
}
```

Mektup rıhtıma geri gelir. Rıza `printf` ve `puts` çekmecelerini açar, iki parçayı alır, sandıktaki `00 00 00 00` boşluklarına yerleştirir. Vinç sandığı kaldırır.

```text
$ gcc merhaba.o -o merhaba
$ ls -l
  1 624 bayt  merhaba.o
 16 008 bayt  merhaba      ← çalıştırılabilir dosya
```

**RIZA:** Al bakalım. **Çalıştırılabilir dosya** (executable). Artık kendi başına yürür.

> **[BULMACA · eşleştir]** Rıza'nın masasında dört fiş ve dört istasyon var. Her fişi yazan istasyonla eşleştir.
>
> - `fatal error: stdoi.h: No such file or directory` → Gümrük · Kâzım (önişleme)
> - `error: expected ',' or ';' before 'printf'` → Tercüme odası · Dilek (derleme)
> - Assembly'yi `.o` nesne dosyasındaki 0 ve 1'lere döken iş → Dökümhane (birleştirme)
> - `undefined reference to 'prinf'` → Rıhtım · Rıza (bağlama)
>
> **Çözüm:** "No such file" önişlemeden, "expected ;" derlemeden, "undefined reference" bağlamadan gelir. Hangi aşamada olduğunu bilirsen hatayı nerede arayacağını da bilirsin.

**DENİZ:** Yani: bağlama dördüncü ve son aşama. Nesne dosyam, `printf` gibi hazır fonksiyonların bulunduğu kütüphanelerle birleştirilir; ortaya çalıştırılabilir dosya çıkar. Fişte "undefined reference" varsa, bağlayıcı bir adı bulamamıştır.

---

### Sahne 10 · TERCÜME ODASI, NOT PANOSU — İÇ · akşam (1.4)

Deniz, sarı notun peşinden Dilek'e döner. Tercüme odasının arka duvarında, Deniz'in daha önce görmediği kocaman bir mantar pano. Panoda yüzlerce sarı not; çoğu katlanmış, kapalı. Panonun üstünde bir tabela: **BEKÇİ DEFTERİ**.

**DENİZ:** Neden beni durdurmadın? Notu yazmışsın ama mektubu geçirmişsin.

**DİLEK:** Çünkü iki tür fiş yazarım. Biri kırmızı: **hata** (error). Programı üretemem, düzeltmeden ilerleyemezsin. Öteki sarı: **uyarı** (warning). Programı üretirim, ama sana "bu büyük ihtimalle yanlış" derim.

**DENİZ:** "Büyük ihtimalle yanlış" ama yine de yapıyorsun.

**DİLEK:** C seni korumaz, hatırlıyor musun? Senin söylediğini yaparım. Ama uyarılarımı **hata gibi ciddiye al**. Birçok tanımsız davranış önce bir uyarı olarak başlar. Sis'e giden yolun ilk tabelaları bu sarı notlardır.

**DENİZ:** (panoya bakarak) Peki bunlar? Katlı olanlar?

**DİLEK:** Ben bu limanın bekçisiyim de. Gördüğüm her şüpheli şeyi deftere yazarım. Ama sen bir şey istemezsen bunların çoğunu sesli okumam. Sessizce geçerim.

**BAYT:** (01010101) Fenerde sana söylemiştim. Notları istemen lazım.

**DİLEK:** Derlerken iki bayrak ekle: `-Wall -Wextra`. Bekçi defterinin tamamını okuturlar. Adı "all", yani "hepsi"; ama tek başına hepsi değil, `-Wextra` üstüne daha fazlasını ekler. İkisi birlikte çoğu şüpheli şeyi masaya döker.

Deniz bir an durur. Cebinden fenerdeki eski dosyasını, `puan.c`'nin ilk halini çıkarır.

```c
#include <stdio.h>

int main(void)
{
    int puan;
    printf("%d\n", puan);
    return 0;
}
```

**DENİZ:** Bunu dün gece bayraksız derlemiştim. Tek kelime etmemiştin.

**DİLEK:** Şimdi sor.

```text
$ gcc -Wall -Wextra puan.c -o puan
puan.c: In function 'main':
puan.c:6:5: warning: 'puan' is used uninitialized [-Wuninitialized]
    6 |     printf("%d\n", puan);
      |     ^~~~~~~~~~~~~~~~~~~~
puan.c:5:9: note: 'puan' was declared here
    5 |     int puan;
      |         ^~~~
```

Panodaki katlı notlardan biri kendiliğinden açılır. Üzerinde aynı cümle, Dilek'in el yazısıyla. Ne zamandan beri orada asılı olduğu belli değil.

**DENİZ:** (sessizce) "puan ilklendirilmeden kullanılıyor." Sis'in ilk izi… bir uyarıymış. Hep oradaymış.

**DİLEK:** Ben hep yazarım. Okunup okunmamak senin elinde.

> **[BULMACA · çoktan seçmeli]** Deniz bir dosyayı derliyor. Ekranda yalnız `warning:` ile başlayan bir mesaj çıkıyor, `error:` yok. Ne olmuştur?
>
> 1. Program üretilmedi; uyarıyı düzeltmeden ilerleyemezsin
> 2. Program üretildi; ama derleyici "bu büyük ihtimalle yanlış" diyor, ciddiye almalısın
> 3. Program üretildi ve kesinlikle doğru çalışır; uyarılar süs
> 4. Uyarılar yalnız `-Wall` yazılınca program üretilmesini engeller
>
> **Çözüm:** 2. Hata programın üretilmesini durdurur; uyarı durdurmaz ama bir şeyin büyük ihtimalle yanlış olduğunu söyler. C'de birçok UB uyarı olarak başlar; bu yüzden uyarılar hata gibi ciddiye alınır.

**DENİZ:** Yani: hata, derleyicinin programı üretemediği durum. Uyarı, programın üretildiği ama derleyicinin "bu büyük ihtimalle yanlış" dediği durum. `-Wall -Wextra` ile uyarıları açarım ve hepsini ciddiye alırım.

---

### Sahne 11 · RIHTIM VE SAAT'İN KULESİ — DIŞ · gece (1.3 · çalıştırılabilir dosya)

Gece. Liman ışıkları. Deniz ve Bayt, rıhtımın ucunda, vincin kaldırdığı sandığın gidişini izliyor. Sandık karanlık bir yapıya doğru taşınıyor: göğe uzanan, içinden düzenli bir ışık atan dev bir kule. **SAAT**.

Saat konuşmaz. Ama yaklaştıkça bir ses duyulur: tik tak değil, bir uğultu. Tek tek adımlar o kadar hızlı ki tek bir notaya dönüşmüş. Kulenin yüzeyinde ışıklar, sıra sıra, bir dalga gibi yanıp söner.

**BAYT:** (fısıltıyla, 00111100) İşlemci. Saniyede milyarlarca adım atar. Senin mektubundaki komutları, dökümhanede dökülen baytları, birer birer uygular.

**DENİZ:** Tanışabilir miyiz?

**BAYT:** O konuşmaz. Yalnız komut alır. Ama selamını iletir.

Kulenin dibinde yüksek bir kemer kapı belirir. Kapının yanında, gölgede, uzun paltolu bir figür; yüzü görünmüyor. Sandık kapıdan içeri alınır.

```text
$ ./merhaba
Merhaba, Makine!
26
```

Saat'in ışıkları bir an sabit kalır. Sonra kapıdaki figür, yere doğru küçük bir kart bırakır.

**KAPI GÖREVLİSİ:** (alçak, resmî bir ses) Durum kodu: sıfır. Teslim alındı.

```text
$ echo $?
0
```

**DENİZ:** Sıfır… `return 0`. Mektubun sonunda yazdığım şey.

**BAYT:** (11111111) Başarı. İşletim sistemi programını açtı, sonra kapattı ve sonucu teslim aldı.

Kesme: **DENİZ'İN ODASI — İÇ · gece.** Boş oda. Ekranda, terminalde iki satır: `Merhaba, Makine!` ve `26`. Koridordan bir ayak sesi yaklaşır, kapı aralanır; içeri bir ışık şeridi düşer. Kimse görünmez. Kapı yavaşça kapanır.

> **[BULMACA · sırala]** Mektubun yolculuğunu baştan sona diz.
>
> 1. Kaynak kod (`merhaba.c`)
> 2. Önişleme (gümrük: `#` satırları)
> 3. Derleme (tercüme odası: assembly)
> 4. Birleştirme (dökümhane: makine kodu, `.o`)
> 5. Bağlama (rıhtım: kütüphanelerle birleşme)
> 6. Çalıştırılabilir dosya (`./merhaba`)
>
> **Çözüm:** Yukarıdaki sıra. Her istasyon bir öncekinin çıktısını alır; bu yüzden ilk hata mektubu orada durdurur ve sonraki istasyonlar onu hiç görmez.

**DENİZ:** Yani: kaynak kod, önişleme, derleme, birleştirme, bağlama, çalıştırılabilir dosya. Üç kere geri döndü çünkü her seferinde bir sonraki istasyona kadar gidebildi.

---

### Sahne 12 · LİMAN — DIŞ · gece, geç (1.3 · sezon ipliği)

Deniz, posta kutusunun dibinde oturuyor. Defterini açar, yeni bir sayfa: üç fiş, yan yana yapıştırılmış. Her birinin altına istasyonun adını yazar. Kenara **?** koymaz.

**DENİZ:** Annemler gördü mü sence?

**BAYT:** Bir ışık yandı. Bir kapı açıldı. (00011010, yaşının sayısında bir an durur) Bence biri baktı.

Kapının yönünden bir ses: iki kişi aynı anda, aynı cümleyi söylüyor. Biri kalın, biri ince. *"Main benim."* Sonra bir üçüncü ses, kibar ve tok: *"Hayır. Main benim."* Nedense o "M" büyük harfle duyuluyor.

Deniz ve Bayt birbirine bakar.

**DENİZ:** Kapıda bir sorun var.

**BAYT:** (10000001) Kapıda her zaman bir sorun vardır.

---

### Akılda tut

- C derlenen bir dildir: kaynak kod çalışmadan önce bir kez çevrilir. Yol şudur: kaynak kod → önişleme → derleme → birleştirme → bağlama → çalıştırılabilir dosya.
- `#` ile başlayan satırlar derleyiciden önce, önişlemci tarafından işlenir: `#include` dosyayı kopyalar, `#define` adı değeriyle değiştirir, yorumlar silinir.
- Hata mesajları hangi aşamadan geldiğini söyler: "No such file" önişlemeden, "expected ;" derlemeden, "undefined reference" bağlamadan.
- Hata programın üretilmesini durdurur; uyarı durdurmaz ama "bu büyük ihtimalle yanlış" der.
- Uyarıları her zaman aç (`-Wall -Wextra`) ve hata gibi ciddiye al: birçok UB önce bir uyarı olarak görünür.

### Sonraki bölümde

Main Kapısı'nda iki kişi aynı iddiada: "Programın başladığı yer benim." Bir üçüncüsü adını büyük harfle yazmış ve kimse onu tanımıyor. Kapı Görevlisi'nin elinde bir kart: 0 mı, 1 mi? Deniz, tanıtım kartları olmadan kimsenin içeri giremediği bir kapıda, bir noktalı virgülün bir satırı nasıl bozabileceğini öğrenecek. **Bölüm 3 · Kapıdaki Yabancı.**
