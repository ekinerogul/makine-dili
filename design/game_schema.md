# Game data schema — visual novel + puzzles

One file per episode: `game/content/<lang>/episode<N>.json` (N = 1..6; `<lang>` = `en` or `tr`). Both languages use exactly the same file names, keys, ids and ordering; only the text the player reads differs.

The JSON keys and enum values are short Turkish words. They are part of the data format, so they are never translated; the tables below give their meaning.

Each file is valid JSON with a single object:

```json
{
  "no": 1,
  "ad": "The Fog Shore",
  "kitap": ["0", "1.1"],
  "ozet": "A 1–2 sentence summary shown on the episode selection screen (no spoilers).",
  "baslangic": "b1-01",
  "sahneler": [
    {
      "id": "b1-01",
      "yer": "deniz-oda",
      "baslik": "Cold open · 3:00 AM",
      "kitapRef": "1.1",
      "satirlar": [
        {"k": "anlatici", "m": "A cursor blinks on the screen..."},
        {"k": "deniz", "m": "Why do I get a different number every time I run it?", "d": "saskin"},
        {"k": "bayt", "m": "Because...", "d": "sevinc", "bit": "11110000"}
      ],
      "kod": null,
      "secim": null,
      "bulmaca": null,
      "sonraki": "b1-02"
    }
  ],
  "akilda": ["3–6 points shown at the end of the episode (its main ideas)"],
  "fragman": "Next episode teaser: 1–3 sentences."
}
```

## Episode fields

| Key | Meaning |
|---|---|
| `no` | episode number (1–6) |
| `ad` | episode title |
| `kitap` | topic numbers the episode covers (e.g. `["1.2", "1.3"]`), shown as "Topics: …" |
| `ozet` | short summary for the season screen |
| `baslangic` | id of the first scene |
| `sahneler` | list of scenes |
| `akilda` | "Remember this" points shown at the end |
| `fragman` | teaser for the next episode |

## Scene fields

| Key | Meaning |
|---|---|
| `id` | scene id, unique within the episode |
| `yer` | background (see below) |
| `baslik` | scene title |
| `kitapRef` | topic number, shown as "Topic: 1.3"; never translated |
| `satirlar` | dialogue lines |
| `kod` | optional C code or terminal output shown on screen (string with `\n`); must be real and compilable |
| `secim` | optional light branching choice |
| `bulmaca` | optional puzzle; opens at the end of the scene and must be solved before moving on |
| `sonraki` | id of the next scene; `null` only in the final scene |

**Backgrounds (`yer`):** `deniz-oda` (Deniz's room) · `ekran-ici` (inside the screen) · `kiyi-feneri` (the Shore Lighthouse) · `sis` (the Fog) · `arsiv` (the Archive) · `liman` (Compiler Harbor) · `gumruk` (customs house) · `tercume` (translation room) · `dokumhane` (foundry) · `rihtim` (docks) · `main-kapisi` (the Main Gate) · `bellek-sokagi` (Memory Street) · `carsi` (the Type Bazaar) · `islemci` (the processor). No other values.

## Dialogue lines (`satirlar[]`)

| Key | Meaning |
|---|---|
| `k` | speaker: `anlatici` (narration, shown in italics) · `arsivci` (the Archivist, documentary voice-over) · `deniz` · `bayt` (Byte) · `kazim` (Kazim) · `dilek` · `riza` (Riza) · `saat` (Clock; does not speak — sound/light description) · `kapi` (the Gatekeeper) · `sis` (the Fog; does not speak — description) |
| `m` | text, 1–3 sentences; `**bold**` and `` `code` `` are allowed. Split long explanations into several lines. |
| `d` | optional emotion: `notr` (neutral) · `sevinc` (joy) · `saskin` (surprised) · `kizgin` (angry) · `dusunceli` (thoughtful) · `gergin` (tense) |
| `bit` | optional, Byte only: 8 characters of 0/1 — the current state of Byte's lamps |

## Choices (`secim`)

Light branching; the story always rejoins.

```json
{"soru": "...", "secenekler": [{"m": "what Deniz says", "tepki": [lines], "git": "b1-04"}]}
```

`git` (go to) is optional; without it the story continues with `sonraki`. Choices never lock out information; they let the player ask a different kind of question ("why?", "what's underneath?", "what if…?").

## Puzzles (`bulmaca`)

Common fields:

```json
{"tur": "...", "soru": "question", "ipucu": "one-sentence hint", "aciklama": "2–4 sentence WHY explanation shown when solved", "basari": [lines], "kitapRef": "1.3"}
```

| `tur` (type) | Extra fields |
|---|---|
| `coktan` (multiple choice) | `secenekler` (options), `dogru` (index of the correct option), optional `yanlisTepki` (`{"0": [lines]}` — a character's reaction to a wrong option; wrong options should be real misconceptions) |
| `bit` (bit lamps) | `baslangic` (start), `hedef` (target), both 8 characters of 0/1. The question states the target as a number or character, never as the bit pattern. |
| `sirala` (put in order) | `ogeler`: 3–6 items in the correct order |
| `bosluk` (fill in the blanks) | `kod` with `___` blanks, `kabul`: accepted answers per blank, e.g. `[["int"], [";"]]` (case-sensitive) |
| `hata` (find the bug) | `kod`, `hataSatiri` (1-based line of the bug), `secenekler` (possible reasons), `dogru` |
| `eslestir` (match) | `ciftler`: 3–5 `[left, right]` pairs |
| `cikti` (predict the output) | `kod`, `secenekler`, `dogru` |

Rules: 4–6 puzzles per episode, at least 3 different types, and at least one `bit` or `cikti` puzzle in every episode. Explanations must be faithful to the C standard and to gcc's behavior.

## Validation

```sh
python3 game/engine/build.py --lang en --validate-only --gcc
```

Checks: valid JSON; required fields; allowed values for `yer`/`k`/`d`; 8-character bit strings; puzzle fields by type; every scene reference exists; every scene is reachable from the start; tone (banned phrases); with `--gcc`, every snippet containing `main` compiles with `gcc -std=c17 -Wall -Wextra`.
