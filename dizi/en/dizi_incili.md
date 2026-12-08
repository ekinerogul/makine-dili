# C: The Machine's Language — Season 1 · Series Bible (shared source for all agents)

## Purpose
The series teaches C topics 0–4 ("About this course" plus chapters 1–4 of the C fundamentals) through a story that takes place inside the computer: it makes visible where the code you write goes inside the machine, what it turns into, and why it behaves the way it does. Tone: documentary-drama + mystery + comedy-drama + science fiction. Game: visual novel + puzzles.

## Hard rules
1. **The C standard and gcc behavior are the source of truth.** Each episode must teach ALL the main ideas of the topics it covers, inside its scenes. Never contradict the standard or what gcc really does. Machine details beyond the episode's topics (real bit patterns, gcc output, x86-64/ARM) may be shown as long as they are correct; mark them as "a later topic".
2. **The story decorates; it never bends the facts.** Every analogy is tied to the real term at the end of the scene (Byte or Deniz says "So: …").
3. **Real people:** Dennis Ritchie, Ken Thompson, Bell Laboratories, UNIX, PDP-7/PDP-11, the B language, the ANSI/ISO standards — only through the ARCHIVIST's narration, as verifiable historical fact. Do NOT write invented quotes or dialogue for them, do not invent their inner lives, do not make them speak as characters in a scene. If you are not sure of a historical fact and cannot run a web search, stay with widely accepted information (e.g. C was developed around 1972 at Bell Labs for UNIX; it descends from the B language; in 1973 UNIX was largely rewritten in C; the K&R book in 1978; 1989 ANSI C / C89, 1990 ISO; C99, C11, C17, C23). C was developed by Dennis Ritchie at Bell Laboratories in 1972 to write UNIX; stay consistent with that.
4. **Tone:** warm, witty, curious; tension in measured doses (mystery, not horror). Profile B9 tone bans: no "easy", "simple", "just", "everyone knows", "Wrong!", "Unfortunately", no exclamation-mark storms. English, second person ("you"). Key terms in **bold** on first use.
5. **Code:** every piece of code in a scene must compile (`gcc -std=c17 -Wall -Wextra`; gcc is available in the workspace). NO syntax from outside chapters 1–4: no `if`, loops, arrays, pointers, `/` and `%` operators, no scanf; printf only with `%d`, `%c`, `%zu`, `\n`. If you show real compiler output, really produce it. Verify bit patterns with python.
6. **Episode skeleton:** Cold open (incident) → Title card note → ARCHIVE (documentary segment, 1–3 scenes) → Acts 1–3 → 4–6 [PUZZLE]s per episode → Closing: "Remember this" (the key points of those topics, in your own words) → Next-episode teaser.
7. **Length:** script text ~2500–4000 words per episode. The game JSON carries the same plot as the script but tighter: 12–22 scenes, 4–14 dialogue lines per scene.

## Characters (same as the table in the doc)
- **Deniz** — you; gets pulled into the screen while writing her first C program. Inquisitive: always asks "why?" and "what's underneath?". The player character.
- **Byte** — a palm-sized being made of 8 small lamps (1 byte = 8 bits). Shows feelings by switching lamps on and off (e.g. 11111111 for joy, 00000001 for embarrassment). Witty, a bit smug, fiercely loyal. A travel companion in the spirit of E.T. Comes from Memory Street; returns home in episode 3.
- **Kazim** — the customs officer at the harbor = the preprocessor. Opens packages (#include) and copies their contents in as they are, swaps labels (#define), throws notes (comments) in the bin. Light bureaucratic humor.
- **Dilek** — the master translator = the compiler. Translates C into assembly; extremely strict about grammar; stops if a single `;` is missing. Writes warning notes ("this cargo looks suspicious").
- **Riza** — the dock worker = the linker. Joins the pieces with ready-made parts from the library (printf); if he can't find one he says "undefined reference".
- **Clock** — a giant who never speaks = the processor (CPU). Only takes orders; billions of steps per second. His "dialogue" is only descriptions of sound and light.
- **The Gatekeeper** — the operating system. Starts the program, calls `main`, and on the way out receives the status code (0 = success).
- **The Archivist** — voice-over that narrates real history over black-and-white archive footage (documentary).
- **The Fog** — what lies beyond the Shore Lighthouse = undefined behavior (UB). The season's mystery. Never speaks; what goes into it sometimes comes out intact, sometimes doesn't.

## The world: Machine Land
The Shore Lighthouse (the edge of the standard; beyond it, the Fog) · Compiler Harbor (four stations: customs house/preprocessing → translation room/compilation → foundry/assembly → docks/linking) · the Main Gate · Memory Street (numbered little boxes, 1 byte each, an address) · the Type Bazaar (every shop is a type; a shop's lens is how its bits are to be read).

## The season's mystery
Programs are going missing: one gives the right result one day and the wrong one the next, another crashes. Deniz solves one case per episode; every solution points at the Fog. Finale: the Fog is not a villain, it is the place where C's rules say nothing at all; C does not protect you, and those who know the rules don't go in there. Season end: Deniz goes home with `return 0;` — but a new file is open on the screen: the teaser for the next season (Season 2: operators, conditions, loops).

## Episodes
| No | Title | Case | Topics |
|---|---|---|---|
| 1 (Pilot) | The Fog Shore | A program that gives two different results when run twice; Deniz is pulled into the screen and meets Byte; Archive: 1969–1973 Bell Labs, UNIX, from B to C; why C is special (low-level, fast, small, doesn't protect you) | "About this course" (UB, C99/C11/C17/C23, pattern lines), 1.1 |
| 2 | Four Stations | Deniz's letter (hello.c) goes missing at the harbor; she tracks it through four stations; compiled vs interpreted (the translator analogy), finding the station from the error message, warning notes and -Wall -Wextra | 1.2, 1.3, 1.4 |
| 3 | The Stranger at the Gate | Two people at the Main Gate both saying "I'm main"; an impostor who writes Main; return 0 and the status code left with the Gatekeeper (0 success, EXIT_SUCCESS/FAILURE); header files = introduction cards (< > vs " "); no ; on a preprocessor line; statement, block, indentation is only for humans; comments (// C99, /* */ don't nest); case sensitivity | 2.1–2.7 |
| 4 | The Numbered Street | Byte goes home; in a house believed empty, the previous tenant's belongings (garbage value); 1 byte = 8 bits, 256 states; int = 4 houses, address = the first house; declaration/assignment/initialization; = vs ==; lvalue (5 = x); globals/static are 0; naming rules and reserved names | 3.1–3.4 |
| 5 | Same Bits, Different Eyes | In the Type Bazaar, a shop whose counter rolls back to zero (unsigned wrap-around) and a number that falls into the Fog one step past INT_MAX (signed overflow is UB); minimum sizes, long varying by system, signed/unsigned, the signedness of char, limits.h, stdint (int32_t, uint8_t), size_t | Ch. 4 intro, 4.1, 4.2, 4.3, 4.4 |
| 6 (Finale) | The Floating Point | Cents vanishing from the accounts (0.1+0.2, float/double, the == ban, money as integer cents); char ID cards (ASCII, 'A'+1, '7'-'0', "A" is two bytes, UTF-8); escape sequences (a single character, \0); the sizeof scale (compile time, size_t, %zu); the three places of void; the secret of the Fog; going home with return 0 | 4.5–4.9 |

## Puzzle ideas (locking scene progress in the game)
Bit lamps (light Byte's lamps to a target number), picking the station from an error message, putting stages in order, finding the faulty line in code, fill-in-the-blank, matching who is speaking (which stage), predicting output, multiple-choice questioning (detective interrogation: ask the witness the right question).
