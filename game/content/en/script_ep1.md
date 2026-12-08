## Episode 1 · The Fog Shore

*A program run twice in the middle of the night gives two different numbers; looking for the answer, Deniz finds herself inside the screen, at the foot of a lighthouse, with an eight-lamped stranger.*

**Topics:** "About this course" (UB, C99/C11/C17/C23, pattern lines) · introduction to C · 1.1 Why is C special?

---

### Scene 1 · DENIZ'S ROOM — INT. · night, 02:47 (About this course · UB)

The room is dark. The only light is the cold blue of the Mac mini's screen. An open notebook on the desk: the first pages of her course notes, copied out by hand, word for word; two small pencilled **?** marks in the margin. Outside, Bodrum has gone quiet; only the hum of the fridge and the click of the keyboard.

On the screen, a short file: `score.c`.

```c
#include <stdio.h>

int main(void)
{
    int score;
    printf("%d\n", score);
    return 0;
}
```

**DENIZ:** (to herself, half-yawning) I opened the box, now I'm looking inside. What could be in there?

She types in the terminal. The compiler says nothing; the silence feels like approval.

```text
$ gcc score.c -o score
$ ./score
21845
```

**DENIZ:** Twenty-one thousand… I didn't put anything in there.

She presses Enter once more.

```text
$ ./score
-1294016
```

*(Note: the numbers here are examples. Nobody can say what will really come out; that is the mystery of the episode.)*

Deniz freezes. Same file, same command, two different answers. The cursor blinks: one, two, three. On the fourth it doesn't go out. A small dot appears in the middle of the screen, then opens like a whirlpool. The room's light leans toward the screen; the notebook's pages rustle.

**DENIZ:** (whispering) Why do I get a different number when I run it twice?

Instead of an answer, the screen pulls her in. The chair is left empty. In the terminal the cursor starts blinking again.

---

### Scene 2 · TITLE CARD NOTE — INT. · black screen (1.1)

Black screen. The sound of a lamp flicking: *tick… tick-tick.* A single line appears in white letters: **C: The Machine's Language**. Beneath it, with the sound of a typewriter: *"Every rule in this series is real. Only the scenery is made up."* Music: a low synth, brown noise, a distant foghorn.

---

### Scene 3 · INSIDE THE SCREEN — INT. · timeless (1.1)

Deniz falls slowly through a void of light. What drifts past her isn't numbers but letters: `i`, `n`, `t`, `;`. Her feet touch a soft, dark floor. The floor is a grid: a faint number in the corner of every square.

In front of her, something the size of a palm hangs in the air. Eight small lamps in a row. When they see Deniz, the lamps light up one by one, then all together: **11111111**.

**BYTE:** Finally, someone came. And at three in the morning. I respect that.

**DENIZ:** (stepping back) You're… so small. May I ask what you are?

**BYTE:** You may, and I'll answer, because nobody here dodges a question. I'm Byte. I have eight lamps; each one is either on or off. A lamp is what you'd call a **bit**: a 0 or a 1. Put eight of them together and you get me: a **byte**.

**DENIZ:** So you're a byte. Literally.

**BYTE:** (lamps drop to 00000001 for a moment, shy) Literally. A bit short, I'll admit, but I'm the smallest addressable unit in the whole computer. In memory, someone like me sits inside every little box.

**DENIZ:** And where am I?

**BYTE:** In Machine Land. The place where everything you write lives. You could also call it "the inside of the computer".

> **[PUZZLE · bit]** To introduce himself, Byte asks Deniz for something: "Show me how many lamps I have — using my lamps." Deniz must light up the number **8** by touching the lamps.
>
> **Solution:** `00001000`. From right to left the lamps are worth 1, 2, 4, 8, 16, 32, 64, 128. For 8, only the fourth lamp is on. (The details of binary are a later topic; for now, counting lamps is enough.)

**BYTE:** (lamps hold at 00001000, then proudly 11111111) There: eight.

**DENIZ:** So: a bit is a single 0 or 1; eight bits side by side make a byte. And if you're that, in flesh and blood…

**BYTE:** In lamps and wire. No flesh here.

---

### Scene 4 · ARCHIVE — INT. · documentary, 1969 (introduction to C)

The image turns black and white. Light film grain, the whirr of a projector. Long grey corridors; machines the size of wardrobes; punched paper tape. Deniz and Byte watch as if from the back row of a cinema.

**ARCHIVIST:** (voice-over, calm, documentary tone) New Jersey. Bell Laboratories (Bell Labs). 1969.

**ARCHIVIST:** Here, Ken Thompson and Dennis Ritchie begin work on a small operating system. It will later be called UNIX. The first version is written in assembly language, on a computer called the PDP-7.

**ARCHIVIST:** Assembly is very close to a machine's instructions. Assembly written for one machine does not run on another. Every new computer means the program has to be written again from scratch.

The footage moves on to the next machine: smaller, a cabinet with rows of switches and lamps on its front panel.

**BYTE:** (looking at his own lamps, whispering) Relatives.

**ARCHIVIST:** In this period, Thompson writes a language called B. B has no types: every value is treated as a single machine "word".

**DENIZ:** (whispering to Byte) If there are no types, how does the computer know what a number is?

**BYTE:** It doesn't. That's exactly what the rest of the story is about.

---

### Scene 5 · ARCHIVE — INT. · documentary, 1972–1978 (introduction to C)

A new machine: the PDP-11. In the archive footage its memory is drawn as a strip numbered not word by word but **byte by byte**.

**ARCHIVIST:** The new machine, the PDP-11, addresses its memory in bytes. B's idea that "everything is a word" struggles here. Dennis Ritchie adds types on top of B: one type for characters, one type for integers.

**ARCHIVIST:** 1972. At Bell Laboratories, the language developed to write UNIX is named: C.

**ARCHIVIST:** In 1973, most of UNIX is rewritten in C. The operating system is no longer tightly bound to one machine's assembly. This opens the way for UNIX to be carried to other machines later on.

**ARCHIVIST:** In 1978, Brian Kernighan and Dennis Ritchie's book *The C Programming Language* is published. Readers call it K&R, after its authors' initials.

The image slowly gains colour. It arrives at the present: a washing machine's circuit board, a car dashboard, a server room, a laptop with a Python window open.

**ARCHIVIST:** Today the Linux kernel, most of the Windows kernel, embedded devices from washing machines to car electronics, and even other languages such as Python itself are written in C.

**DENIZ:** Python itself? The program that runs Python is written in C?

**BYTE:** (lamps 10101010, a knowing wave) Ask Python and it'll say "I'm free." Look underneath and you'll see C.

**DENIZ:** So: C was born in 1972 at Bell Labs to write UNIX, by adding types on top of B. Today it sits underneath even other languages.

---

### Scene 6 · SHORE ROAD — EXT. · dusk (1.1)

Colour returns. Deniz and Byte walk along a shore road where the grid floor ends. On one side, data flowing like a glowing sea; on the other, in the distance, a harbor, a gate, a street of numbered houses and shops with colourful awnings. At the end of the road, a lighthouse.

**DENIZ:** Why does everyone take C so seriously? There's Python, there's JavaScript.

**BYTE:** Four reasons. I'll show you as we walk.

Byte glides to the door of a house by the road. Above the door, a brass plate: **0x7ffc…**

**BYTE:** One: it's **low-level**. In C you work with memory directly. You can see where a variable sits in memory and go straight to that door number — its **address**.

**DENIZ:** I can't see that in other languages?

**BYTE:** In most of them the doors are covered with a painted wall. Here the door number is written up.

A courier passes along the road, holding a thick, translated book. Running, never stopping.

**BYTE:** Two: it's **fast**. C code is translated directly into machine language before it runs. While the program runs, there's no other program next to it reading it line by line — no **interpreter**. The courier doesn't translate on the road; the book was translated in advance.

Byte shows the tiny bag on his back. Three or four tools inside; that's all.

**BYTE:** Three: it's **small**. The language itself has few rules. Writing to the screen, maths, text work… those aren't inside the language, they live in **libraries**. When you need them, you borrow them from the workshop in town.

The road leads onto a pier. The pier has no railing. On another pier across the water there are tall yellow railings and a warning sign: *"Python Pier — Caution: you may fall."*

**BYTE:** Four: **it doesn't protect you.** Python warns you when something goes wrong. C usually trusts you and does what you say. Write to the wrong address, and it writes there.

**DENIZ:** (looking down over the edge of the pier) That's a bit scary.

**BYTE:** (lamps 00111100, soft) Not scary. Honest. That's why learning C also teaches you to think carefully. When there's no railing, you watch where you step.

> **[PUZZLE · match]** Match the four sights on the shore road with C's four qualities.
>
> - The number plate above the door → Low-level: you access memory and addresses directly
> - The courier carrying a book translated in advance → Fast: the code is translated into machine language beforehand, no interpreter in between
> - The tiny bag with three tools → Small: the language has few rules, the rest comes from libraries
> - The pier with no railing → Doesn't protect you: C trusts you; write to the wrong address and it writes there
>
> **Solution:** The pairs above. Together, the four make C a language that is both powerful and demanding of care.

**DENIZ:** So: a language that's low-level, fast, small, and doesn't protect me. Its power and its danger come from the same place.

**BYTE:** (11111111) Write that in your notebook.

---

### Scene 7 · THE SHORE LIGHTHOUSE — INT. · night (About this course · C versions)

Inside, the lighthouse is a narrow stone spiral staircase. Inscriptions carved into the walls, each on a stone of a different colour, stacked one over another like the rings of a tree. The light comes down from above, turning as it falls.

The lowest, worn stone: **C89 / C90**. Right above it: **C99**. Then **C11**, **C17**, and at the very top, still bright and freshly carved: **C23**.

**DENIZ:** What are these? They look like gravestones.

**BYTE:** The opposite. Birth inscriptions. The lighthouse is where C's rules are written down: the **standard**. Every compiler promises to work by these rules. The rules get updated from time to time; each update is added to the wall as an inscription.

**DENIZ:** Are the numbers years?

**BYTE:** Years. C99 is nineteen ninety-nine, C11 twenty eleven, C17 twenty seventeen, C23 twenty twenty-three. The bottom stone is when the rules were first written down as a shared standard: in 1989 by ANSI in America, in 1990 internationally by ISO.

Deniz touches the C99 stone. A small relief on it: two slanted lines, `//`.

**BYTE:** Some stones brought new things into the language. The `//` comment, which runs to the end of the line, came with C99, for example. You'll see the details at the Main Gate.

**DENIZ:** Which one am I learning?

**BYTE:** Your course is based on **C17**. It notes the C23 differences separately. So that stone is your compass. (in front of C17, lamps 00010001, a two-light salute)

**DENIZ:** So: C99, C11, C17, C23 are versions of the C standard; the number shows the year. What I'm learning is written for C17.

---

### Scene 8 · THE SHORE LIGHTHOUSE, THRESHOLD — INT. · night (About this course · pattern lines)

At the top of the stairs, a heavy door opens onto the lamp room. Where the lock should be, there's a stone tablet. A line is carved into it, but the words are strange: plain English words.

`type name = value;`

**DENIZ:** Is that C? There's no keyword called `type`.

**BYTE:** Good eye. This is a **pattern** line (syntax). Not an example — the **skeleton** of a construct. Placeholder words like `type`, `name`, `value` get replaced by your own code. Your course has lines like this too.

**DENIZ:** So if I copy the tablet as it is, the door won't open.

**BYTE:** It won't. The compiler will ask, "What's a `type`?" You have to dress the skeleton.

Deniz remembers her own `score.c` file. An empty slot appears below the tablet; half a line glows inside it.

> **[PUZZLE · fill-in]** The pattern is `type name = value;`. Deniz wants to give her `score` box a starting value as she declares it: integer type, value zero.
>
> `___ score = ___;`
>
> **Solution:** `int score = 0;` The pattern's `type` became `int`, `name` became `score`, `value` became `0`. The name of this kind of line (initialization) and its details come in Episode 4, on Memory Street.

The door swings slowly open. A turning light sweeps out from inside.

**BYTE:** So: a pattern line is a template; the plain words are placeholders, and real C goes in their place.

---

### Scene 9 · THE SHORE LIGHTHOUSE, LAMP ROOM AND BALCONY — INT./EXT. · night (About this course · UB)

The lamp room is made of glass. A giant lens turns, drawing a long white path of light across the sea. Where the light falls, the water is clear, every wave sharp. Beyond the line where the light ends: a thick, milky **Fog**. The sound stops there too: the murmur of the waves is smothered when it reaches the fog.

Deniz steps out onto the balcony. There's no wind, yet the fog stirs.

**DENIZ:** Why does the light reach that far and no farther?

**BYTE:** (lamps 00011000, serious) Because the lighthouse's light is everything the standard says. Where the light falls, what happens is certain: write `return 0;` and the program ends successfully; `printf` prints. The Fog is where the standard says **nothing at all**.

**DENIZ:** What does "says nothing" mean? Is it forbidden?

**BYTE:** Stranger than that. If it were forbidden, the compiler would stop you. Here there's no rule: the standard doesn't say what will happen. This is called **undefined behavior**, **UB** for short. The program might crash, give a wrong result, or seem to work.

> **[PUZZLE · multiple choice]** Byte points to a buoy at the edge of the fog: "We'll hang the definition of UB on this buoy. Which one?"
>
> 1. An error where the compiler stops the program
> 2. A situation where the C standard doesn't say what will happen: the program might crash, give a wrong result, or seem to work
> 3. A situation where the program crashes every time
> 4. A situation where warnings are turned off
>
> **Solution:** 2. With UB the compiler isn't required to stop you, and the result may not be the same every time. Crashing, giving a wrong result and looking right are all possible.

A small boat comes out of the fog and into the path of light. Intact. Then a second one enters the edge of the fog and is never seen again. A third comes out, but with its sail on backwards.

**DENIZ:** (after a long silence) My `score` variable. I never gave it a value. Then I looked inside.

**BYTE:** Yes. That box is a house where nobody knows who lived before. Whatever the previous tenant left behind, that's what's in there. C doesn't clean the box for you. Reading a value like that is a mistake; in some cases it means walking straight into the Fog. (That story is on the Numbered Street.)

> **[PUZZLE · output]** If Deniz runs `score.c` (the version from Scene 1, with `int score;`) a third time, what will she see on the screen?
>
> 1. `0`
> 2. `21845`
> 3. The same number as the first run, every time
> 4. Unpredictable: a garbage value is being read; the standard doesn't say what will happen
>
> **Solution:** 4. The contents of a box with no value are "whatever was left in that box before". One day it might be 0, the next day another number. You can't rely on which one comes out; the right answer isn't a number but "unpredictable".

**DENIZ:** And if one day it printed `0`? Exactly the number I wanted. Would that count as working?

**BYTE:** (lamps go out one by one, then a single one slowly comes on: 00000001) That's the Fog's sneakiest trick. Sometimes it gives you exactly the result you wanted. But **seeming to work doesn't prove it's correct.** Tomorrow, on another computer, with another compiler setting, the same program could do something else.

**DENIZ:** So: UB is when the standard doesn't say what will happen. Even if the result comes out right, that's luck; the program isn't correct.

---

### Scene 10 · THE FOG SHORE — EXT. · night (1.1 · doesn't protect you)

At the foot of the lighthouse, a rocky shore. The fog stands a few steps away like a wall. Now and then a light flashes inside it: a number. `21845`. Then it goes out. Somewhere else: `-1294016`.

**DENIZ:** (a step toward the fog) My numbers are in there.

**BYTE:** (gliding in front of Deniz, lamps 10000001: two watchful lights at the edges) Don't go in. The Fog isn't a bad guy; it doesn't talk, doesn't get angry, doesn't try to trick you. (a brief pause) It has no rules, that's all. Whatever goes in sometimes comes out intact, sometimes doesn't. And nobody can tell you which it'll be.

**DENIZ:** Why didn't the compiler stop me? I typed `gcc score.c -o score` and it didn't say a word.

**BYTE:** Remember the fourth reason: it doesn't protect you. It does what you say. But at the harbor there's a translator who reads every letter. She writes little notes in the margin. If nobody asks, she keeps most of them in her pocket.

**DENIZ:** How do I ask for the notes?

**BYTE:** (lamps 01010101, a mysterious blink) You'll learn that at the harbor.

Deniz looks at the sea and fixes her file in her head.

```c
#include <stdio.h>

int main(void)
{
    int score = 0;
    printf("%d\n", score);
    return 0;
}
```

The two numbers at the edge of the fog go out. The lighthouse beam licks the shore for a moment, and a single number appears on the shore, inside the light, sharp: `0`. The same every time she looks.

**DENIZ:** So: looking into a box before giving it a value takes me into the Fog. If I give it a value, I stay inside the light.

---

### Scene 11 · THE SHORE LIGHTHOUSE, BALCONY — EXT. · night, late (1.1 · season hook)

Deniz leans on the balcony railing (the lighthouse's only railing). In the distance, along the shore, the lights of the land: harbor cranes, a tall arched gate, a long numbered street, a bazaar with colourful awnings. Farther still, inside the fog, two faint villages.

**DENIZ:** I fixed the program. Can I go home now? Write `return 0;` and leave?

**BYTE:** (lamps 00100100, like two little eyes) I wish it were that short. `return 0;` really is the way out through the gate. But that gate, the **Main Gate**, is the arch over there. And right now you're on the wrong side of it.

**DENIZ:** Meaning?

**BYTE:** A program follows a road when it leaves home and comes here. You're going to walk that road backwards. First the harbor: where letters get translated. Then the gate. Then the memory houses, then the bazaar of types. Everywhere, someone has a problem. Lately programs have been going missing; one gives the right result one day and the wrong one the next.

**DENIZ:** And all the trails lead to the Fog?

**BYTE:** I don't know. (his lamps flicker for a moment) But you know how to ask questions. That's what's needed most around here.

Deniz takes her notebook out of her pocket — the only thing that stayed with her as she fell into the screen. On a fresh page she writes: *"Fog = UB. Seeming to work ≠ correct."* She doesn't put a **?** in the margin.

**DENIZ:** Okay. To the harbor.

**BYTE:** (11111111) To the harbor.

The camera pulls back from the lighthouse beam. The fog seems to have moved one step closer to the shore. Or maybe not. The sound cuts out.

---

### Scene 12 · DENIZ'S ROOM — INT. · night, 03:12 (About this course · tag scene)

The empty room. The chair is still turning slightly. The terminal is open on the screen; a new line appears without anyone typing:

```text
$ ./score
0
```

The cursor blinks. One, two, three. On the fourth, a small eight-lamp icon in the corner, as if winking: **00000001**.

---

### Remember this

- C is the language Dennis Ritchie developed at Bell Laboratories in 1972 to write UNIX; today it sits underneath operating system kernels, embedded devices and languages like Python.
- Four things make C special: it's low-level (you access memory and addresses directly), it's fast (translated into machine language in advance, no interpreter), it's small (few rules, the rest from libraries), and it doesn't protect you (it does what you say; write to the wrong address and it writes there).
- **UB** (undefined behavior): a situation where the standard doesn't say what will happen. The program might crash, give a wrong result, or seem to work. Seeming to work doesn't prove it's correct.
- C99, C11, C17, C23 are versions of the standard; the number shows the year. Your course is based on C17 and notes C23 differences separately.
- Pattern lines are skeletons, not examples: placeholder words like `type`, `name`, `value` get replaced by your own code.

### Next time

A mailbox at the harbor, and a letter dropped into it: `hello.c`. The reply never comes that night; the letter has gone missing at one of four stations. A bureaucratic customs officer, a translator who won't forgive a single semicolon, a silent foundry, and a dock worker who says "nobody by that name at this address". Deniz will learn to tell, from an error message, who wrote it. **Episode 2 · Four Stations.**
