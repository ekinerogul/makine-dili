# C: The Machine's Language — Season 1

A visual novel + puzzle game that teaches C programming as a six-episode series set inside the computer. It runs on phones, iPad and desktop browsers. The game can also be played in Turkish (switch with the **TR** button on the season screen).

At three in the morning, Deniz runs the same program twice and gets two different numbers — and is pulled into the screen. Together with Byte, a being made of eight lamps, she travels through Machine Land and sees where her code goes, what it turns into, and why it behaves the way it does. Each episode solves one case, and every solution points at the Fog: the place where C's rules say nothing at all.

<p>
<img src="screenshots/season-en.png" width="240" alt="Season screen (English)">
<img src="screenshots/scene-en.png" width="240" alt="A scene: Byte and the code panel">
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

Play online: **https://ekinerogul.github.io/makine-dili/** (Turkish: `/tr/`)

The built game lives in `docs/` and is published with GitHub Pages (**Settings → Pages → Deploy from a branch**, branch `main`, folder `/docs`):

- English: `docs/index.html`
- Turkish: `docs/tr/index.html`

The **TR / EN** switch on the season screen moves between the two languages. Progress is kept on the device, separately for each language (in the browser's localStorage); you can download a backup and load it again from Settings.

## Building

All you need is Python 3 (no extra packages).

```sh
python3 build.py          # writes docs/index.html and docs/tr/index.html
python3 build.py --gcc    # also compiles the game's C code with gcc
python3 -m http.server -d docs 8000
# in the browser: http://localhost:8000  (Turkish: http://localhost:8000/tr/)
```

To build or only validate a single language:

```sh
python3 game/engine/build.py --lang en --validate-only
python3 game/engine/build.py --lang tr -o /tmp/game-tr.html
```

The script checks the schema (fields, scene links, puzzle structure, tone) and lists any problems.

## Project structure

```
game/
  content/
    en/
      series_bible.md     characters, world, writing rules
      script_ep1–6.md     episode scripts (full text)
      episode1–6.json     game data (schema: design/game_schema.md)
    tr/
      episode1–6.json     Turkish game data (same structure)
  engine/
    template.en.html      visual novel engine, English UI
    template.tr.html      the same engine, Turkish UI
    build.py              validation + build (--lang en|tr)
design/
  game_schema.md          game data schema
  translation_guide.md    translation rules and glossary
screenshots/              README images
docs/                     built game (index.html, tr/index.html)
build.py                  builds both languages
```

## Adding an episode

1. Write `game/content/en/episode<N>.json` following `design/game_schema.md` (scenes, speaking characters, puzzles).
2. Put the Turkish version under `game/content/tr/` with the same name, keys and ids; translate only the text the player reads (see `design/translation_guide.md`).
3. Check it with `python3 game/engine/build.py --lang <en|tr> --validate-only --gcc`, then rebuild `docs/` with `python3 build.py`.

UI text lives in `game/engine/template.en.html` and `game/engine/template.tr.html`; a change to the engine has to be made in both templates.

## Notes

- The compiler output shown in the game was really produced with gcc 13 on x86-64 Linux. On an Apple Silicon Mac, clang words its messages differently and the assembly shows ARM64 instructions; the stages are the same.

## License

All rights reserved. See [LICENSE](LICENSE).
