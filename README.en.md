[Türkçe](README.md) · **English**

# C: The Machine's Language — Season 1

A visual novel + puzzle game that teaches C programming as a six-episode series set inside the computer. It runs on phones, iPad and desktop browsers, and can be played in Turkish and English.

At three in the morning, Deniz runs the same program twice and gets two different numbers — and is pulled into the screen. Together with Byte, a being made of eight lamps, she travels through Machine Land and sees where her code goes, what it turns into, and why it behaves the way it does. Each episode solves one case, and every solution points at the Fog: the place where C's rules say nothing at all.

<p>
<img src="ekran-goruntuleri/sezon-en.png" width="240" alt="Season screen (English)">
<img src="ekran-goruntuleri/sahne-en.png" width="240" alt="A scene: Byte and the code panel">
</p>

## Episodes

| No | Title | Topics |
|---|---|---|
| 1 | The Fog Shore | Undefined behavior (UB), versions of the C standard (C99, C11, C17, C23), syntax patterns, what makes C special |
| 2 | Four Stations | Compiled vs. interpreted languages; preprocessing → compilation → assembly → linking; error and warning messages, `-Wall -Wextra` |
| 3 | The Stranger at the Gate | `main`, `return 0` and the status code; header files and `#include`; preprocessor directives; statements, blocks, comments; case sensitivity |
| 4 | The Numbered Street | Memory, bytes and addresses; declaration, assignment, initialization; garbage values; naming rules |
| 5 | Same Bits, Different Eyes | Integer types, `signed`/`unsigned`, overflow and wrap-around, `<limits.h>`, `<stdint.h>`, `size_t` |
| 6 | The Floating Point | `float`/`double`, `char` and ASCII, escape sequences, `sizeof`, `void` |

Puzzle types: bit lamps, multiple choice, put in order, fill in the blanks, find the bug, match, and predict the output. The "Why?" explanation of every solved puzzle is collected in the in-game notebook.

## Playing

The built game lives in `docs/` and can be published directly with GitHub Pages:

- Turkish: `docs/index.html` → `https://<your-username>.github.io/<repo-name>/`
- English: `docs/en/index.html` → `https://<your-username>.github.io/<repo-name>/en/`

The **TR | EN** switch on the season screen moves between the two languages. Progress is kept separately for each language (in the browser's localStorage); you can download a backup and load it again from Settings.

For GitHub Pages: **Settings → Pages → Build and deployment → Deploy from a branch**, branch `main`, folder `/docs`.

## Building

All you need is Python 3 (no extra packages).

```sh
python3 derle.py          # writes docs/index.html and docs/en/index.html
python3 derle.py --gcc    # also compiles the game's C code with gcc
python3 -m http.server -d docs 8000
# in the browser: http://localhost:8000  (English: http://localhost:8000/en/)
```

To build or only validate a single language:

```sh
python3 dizi/motor/derle.py --dil en --yalniz-dogrula
python3 dizi/motor/derle.py --dil en -o /tmp/game-en.html
```

The script checks the schema (fields, scene links, puzzle structure, tone) and lists any problems.

## Folders

```
dizi/
  tr/                   Turkish data
    dizi_incili.md      characters, world, writing rules
    senaryo_b1–b6.md    episode scripts (full text)
    oyun_b1–b6.json     game data (schema: belgeler/oyun_semasi.md)
  en/                   English data (same file names and structure)
  motor/
    sablon.html         visual novel engine, Turkish UI
    sablon.en.html      the same engine, English UI
    derle.py            validation + build (--dil tr|en)
    ornek_bolum.json    small sample episode for testing the engine
belgeler/
  oyun_semasi.md        game data schema (Turkish)
  ceviri_rehberi.md     Turkish → English translation guide and glossary
ekran-goruntuleri/      README images
docs/                   built game (index.html, en/index.html)
derle.py                builds both languages
```

## Adding or translating an episode

1. Write `dizi/tr/oyun_b<N>.json` following `belgeler/oyun_semasi.md` (scenes, speaking characters, puzzles).
2. For a translation, put the same file under `dizi/en/` with the same name, keys and ids; translate only the text the player reads (see `belgeler/ceviri_rehberi.md`).
3. Check it with `python3 dizi/motor/derle.py --dil <tr|en> --yalniz-dogrula --gcc`, then rebuild `docs/` with `python3 derle.py`.

UI text lives in `dizi/motor/sablon.html` (Turkish) and `dizi/motor/sablon.en.html` (English); a change to the engine has to be made in both templates.

## Notes

- The compiler output shown in the game was really produced with gcc 13 on x86-64 Linux. On an Apple Silicon Mac, clang words its messages differently and the assembly shows ARM64 instructions; the stages are the same.

## License

All rights reserved. See [LICENSE](LICENSE).
