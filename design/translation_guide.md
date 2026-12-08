# Translation guide — Turkish ↔ English

The game ships in two languages: `game/content/en/` and `game/content/tr/`. Both folders use **exactly the same file names, JSON structure, keys, ids, ordering, enum values and field names**. When translating an episode in either direction, translate only the text the player reads. Never translate: JSON keys, `id`, `kitap`, `kitapRef`, `tur`, `yer`, `k` (speaker key), `d` (emotion), `bit`, `onKosul`, `dogru`/`hataSatiri` indices, `kabul` answers that are C code, `baslangic`/`sonraki`/`git` references.

## Voice
Warm, curious, patient, second person ("you"). Plain, clear English for a self-taught adult learner. Keep the same level of detail; do not shorten explanations or drop steps. Keep the "why" focus. Avoid: "easy", "simple", "just", "obviously", "everyone knows", "Wrong!", "Unfortunately", exclamation-mark storms. Keep `**bold**` and `` `code` `` markup exactly where it makes sense.

## C code, compiler output, numbers
- C code stays C. Translate **comments and string literals that are prose** inside code (e.g. `// 4-byte box` instead of `// 4 baytlık kutu`, `printf("Hello, Machine!\n")`). Keep identifiers as they are unless an identifier is a Turkish word that the surrounding text explains (e.g. `yas`, `sayac`, `puan`): translate those to natural English identifiers (`age`, `counter`, `score`) CONSISTENTLY within a question/scene, and update every place that refers to them (text, code, answers in `kabul`, output in `secenekler`). If changing an identifier would change line numbers, column numbers or byte counts shown in real compiler output, recompile with `gcc -std=c17 -Wall -Wextra` (gcc is available) and use the REAL new output; never invent compiler output.
- gcc messages are English already: keep them verbatim. File names in messages must match the code (e.g. if `merhaba.c` becomes `hello.c`, re-run gcc to get the real message).
- Numbers, bit patterns, addresses, hex: unchanged (verify with python if anything depends on string length, e.g. `sizeof("...")` of a translated string literal — recompute and fix the numbers).
- A question whose correct answer depends on Turkish text (e.g. Turkish characters ç/ş/ğ being 2 bytes in UTF-8, `"ş"`) keeps the Turkish character as the example — it is about non-ASCII letters, explain it as such ("a non-ASCII letter like ş or é").

## SVG text
If data contains SVG, translate `<text>`/`<tspan>` contents and `<title>`. After translating, English may be longer: re-render with Playwright (installed) on a dark background at 640px and 360px width and fix any overflow/overlap by shortening wording, adjusting font-size (min 13) or x positions. Keep marker ids unique.

## Glossary (use consistently)
| Turkish | English |
|---|---|
| Makine Diyarı | Machine Land |
| Sezon 1 / Bölüm N | Season 1 / Episode N |
| Konu: 3.2 / Konular: | Topic: 3.2 / Topics: |
| Akılda tut | Remember this |
| Not defteri | Notebook |
| ileriki bir konu | a later topic |
| Makinenin Dili (dizi/oyun adı "C: Makinenin Dili") | The Machine's Language ("C: The Machine's Language") |
| Kıyı Feneri | the Shore Lighthouse |
| Sis | the Fog |
| Derleyici Limanı | Compiler Harbor |
| gümrük / tercüme odası / dökümhane / rıhtım | customs house / translation room / foundry / docks |
| Main Kapısı | the Main Gate |
| Bellek Sokağı | Memory Street |
| Türler Çarşısı | the Type Bazaar |
| Deniz | Deniz (keep) |
| Bayt | Byte (the character) |
| Kâzım | Kazim |
| Dilek | Dilek (keep) |
| Rıza | Riza |
| Saat | Clock |
| Kapı Görevlisi | the Gatekeeper |
| Arşivci / ARŞİV | the Archivist / ARCHIVE |
| tanımsız davranış (UB) | undefined behavior (UB) |
| önişleme / derleme / birleştirme / bağlama | preprocessing / compilation / assembly / linking |
| önişlemci / derleyici / birleştirici / bağlayıcı | preprocessor / compiler / assembler / linker |
| çalıştırılabilir dosya | executable |
| nesne dosyası | object file |
| başlık dosyası | header file |
| bildirim / tanım | declaration / definition |
| ilklendirme / atama | initialization / assignment |
| çöp değer | garbage value |
| taşma / sarılma | overflow / wrap-around |
| kayan noktalı | floating-point |
| kaçış dizisi | escape sequence |
| deyim / blok / ifade | statement / block / expression |
| kalıp (syntax iskeleti) | pattern (syntax skeleton) |

