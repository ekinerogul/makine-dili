## Episode 2 · Four Stations

*Deniz sends a letter home (`hello.c`), but the letter goes missing at the harbor; all she has are return slips, and every slip carries the handwriting of the station that wrote it.*

**Topics:** 1.2 Compiled vs interpreted languages · 1.3 The compilation process: 4 stages · 1.4 Errors and warnings · "Remember this"

---

### Scene 1 · COMPILER HARBOR — EXT. · dawn (1.3)

A purple dawn. Cranes, ropes, stacks and stacks of crates. A file name on top of every crate: `main.c`, `game.c`, `test.c`. On the docks, an old-fashioned red mailbox; on it, a brass plate: **INCOMING LETTERS — `gcc`**.

Deniz sits on a crate, writing fast in the notebook on her knee. Byte hovers over her shoulder.

**BYTE:** If you want to send word home, write a letter. The harbor translates every letter into the language the machine understands; when the translated letter runs, your voice gets out.

**DENIZ:** If my folks see one line on the screen in the morning, that's enough. Something like "Hi, I'm okay."

**BYTE:** (00011010) Put your age in too. So they know who's sitting in front of the screen.

Deniz writes. Sleepy, in a hurry. The letter goes like this:

```c
#include <stdoi.h>

#define GREETING "Hello, Machine!\n"

/* Prints a greeting on the screen */
int main(void)
{
    int age = 26                // 4-byte box
    printf(GREETING);
    prinf("%d\n", age);
    return 0;                   // to the operating system: success
}
```

*(Note to the viewer: there are three typos in this letter. Deniz doesn't see them yet. The `\n` at the end of `GREETING`'s value is a newline; `printf(GREETING)` prints that text exactly as it is.)*

Deniz folds the paper and drops it in the mailbox. Gears turn inside the box; a bell rings.

```text
$ gcc hello.c -o hello
```

A few seconds. Then a single sheet shoots out of the box's mouth: a **return slip** with a red stamp.

```text
hello.c:1:10: fatal error: stdoi.h: No such file or directory
    1 | #include <stdoi.h>
      |          ^~~~~~~~~
compilation terminated.
```

**DENIZ:** Where… is my letter? What does this mean?

**BYTE:** (lamps 00000001) It means the letter was stopped somewhere. But here's the good news: every station writes its return slips in its own handwriting. Learn to read the slip and you'll find where the letter got lost.

**DENIZ:** (holding the slip up to the light) Then we follow the trail.

---

### Scene 2 · TITLE CARD NOTE — INT. · black screen (1.3)

Black screen. A single strike of a postal bell. **C: The Machine's Language**. Beneath it: *Episode 2 · Four Stations*. In the background, a harbor: crane noise, waves, the ticking of a giant clock in the distance. But the ticking is very, very fast; too fast for a human ear to tell apart.

---

### Scene 3 · ARCHIVE — INT. · documentary, the 1970s and today (1.2 · 1.3)

Black-and-white footage. The green letters of a terminal, punched paper, the clatter of a teletype.

**ARCHIVIST:** (voice-over) On the first UNIX systems, turning a C program into something the machine can run is not a single step. Separate programs run in sequence: one handles the `#` lines, one translates C into assembly, one casts the assembly into machine code, and the last one joins the pieces together.

**ARCHIVIST:** Today it is still the same. You type one word in the terminal: `gcc`. gcc is one of the most widely used compilers; clang is another. But behind the curtain, `gcc` still calls separate programs in sequence. On a Linux computer today their names are `cc1` (which does preprocessing and compilation together), `as`, and `collect2`, which calls the linker.

The footage turns to colour: someone writing Python on a laptop. The camera dives into the screen; underneath the Python code another program is running, and underneath that, C.

**ARCHIVIST:** Not every language works this way. In languages like Python, the code is not translated in advance; an **interpreter** program reads the code line by line while it runs and carries it out. That interpreter is itself usually a program written in C and compiled in advance.

**DENIZ:** (whispering) So while Python runs, there's a C program behind it, translating out of breath.

**BYTE:** And when you write C, that person in the back isn't there. The translation is already finished.

---

### Scene 4 · THE HARBOR, TWO TRANSLATOR BOOTHS — EXT. · morning (1.2)

At the entrance to the docks, two booths side by side. One door says **BOOK TRANSLATOR**, the other **SIMULTANEOUS INTERPRETER**. The book translator's booth is quiet; on the desk, a thick, finished, bound book. In the simultaneous interpreter's booth there are headphones, a microphone, a red "LIVE" light; the interpreter is listening to a speech and translating on the spot, sweat on her forehead.

**DENIZ:** I know this one. One night I read about the difference between compiled and interpreted languages online. It used a translator analogy. I loved it.

**BYTE:** (10101010) Go on, then. I'd like to hear it too.

**DENIZ:** A compiled language is like a book translator. She translates the whole book **in advance**, once. A separate book comes out of it; the reader never even sees the translator again. And it's quick to read, because the translation is done.

**BYTE:** The `.exe` files on Windows are that finished book. A file that runs on its own.

**DENIZ:** An interpreted language is the simultaneous interpreter. She translates **during** the speech, sentence by sentence. If the interpreter isn't there, nobody understands anything: you need both the text and the interpreter. And because she translates every sentence in the moment, it's slower.

**BYTE:** Something's missing. Mistakes.

Deniz thinks. On the book translator's desk there's a page with a note in red pen in the margin: *"This sentence makes no sense. Not printing until it's fixed."*

**DENIZ:** The book translator spots a nonsense sentence during translation, before the book is printed. The simultaneous interpreter only trips over that sentence when she gets to it. Everything's fine until the fiftieth minute of the speech.

| | Compiled, e.g. C | Interpreted, e.g. Python |
|---|---|---|
| When it's translated | Before running, once | While running, line by line |
| Result | A file that runs on its own | Needs source code + interpreter |
| When errors show up | Mostly during compilation | When that line is reached |
| Speed | Very fast | Slower |

> **[PUZZLE · multiple choice]** A Python program has a typo on line 50. The program starts running from line 1. When is the error noticed?
>
> 1. Before the program runs at all, during compilation
> 2. When execution reaches that line; the first 49 lines will already have run
> 3. Never; the interpreter skips errors
> 4. When the computer boots up
>
> **Solution:** 2. The interpreter translates the code line by line while it runs; it only trips over the error when its turn comes. In C, most errors are caught during compilation, before the program has run at all.

**DENIZ:** So: C is a compiled language. The source code is translated once before it runs, producing a file that runs on its own; most errors show up during that translation.

**BYTE:** And your letter got stuck somewhere during that translation. Come on, after the slip.

---

### Scene 5 · THE CUSTOMS HOUSE — INT. · morning (1.3 · Preprocessing)

A dim customs building. Yellow lamps, a long counter, shelves up to the ceiling behind it; labelled parcels on the shelves: `stdio.h`, `stdlib.h`, `math.h`. Behind the counter, glasses pushed down to the tip of his nose, sleeve protectors on, an officer: **KAZIM**. On his desk, three stamps: COPIED, REPLACED, SHREDDED.

**KAZIM:** (without looking up) Queue number?

**DENIZ:** There's no queue. There's nobody here.

**KAZIM:** Procedure is procedure. (tears off a number and hands it over: 1) Here you are, number one. I am the **preprocessor**. This is the first place a letter enters the harbor. Regulation, article one: every line that starts with `#` is my business.

Deniz hands over the return slip. Kazim reads it, turns to the shelves, runs his finger along the `s` section.

**KAZIM:** `stdoi.h`. There is no such parcel, ma'am. There is `stdio.h`. Standard input/output. Yours has swapped two letters.

**DENIZ:** (covering her face) I wrote `oi` instead of `io`.

**KAZIM:** It happens, it happens. Half the letters written at night get stuck with me. When I can't find the parcel you asked for, I'm obliged to stop: "No such file or directory". If you see that sentence on a slip, come straight here. I'll have written it.

> **[PUZZLE · faulty line]** Kazim spreads Deniz's letter out on the counter. Which line got stuck at customs, and why?
>
> ```c
> #include <stdoi.h>
>
> #define GREETING "Hello, Machine!\n"
> ```
>
> 1. Line 1: there is no header file called `stdoi.h`; the preprocessor can't find the file to copy
> 2. Line 1: the `#include` line is missing a `;` at the end
> 3. Line 3: `#define` names must be written in lowercase
> 4. Line 3: the text must be written in single quotes
>
> **Solution:** 1. An `#include` line tells the preprocessor "copy the contents of this file here"; if the file doesn't exist, preprocessing stops. `#` lines don't end with `;` (they aren't C statements, they're preprocessor instructions); and `ALL_CAPS` is the convention for `#define` names.

Deniz fixes it: `#include <stdio.h>`. Kazim processes the letter, narrating as he goes. Every move comes with the thump of a stamp.

**KAZIM:** Article one: `#include <stdio.h>`. (goes to the shelf, opens the `stdio.h` parcel, copies its contents onto the top of the letter exactly as they are) Copied. (*thump*)

The letter grows longer and longer; it spills off the counter onto the floor, paper all the way to the door.

**KAZIM:** Article two: `#define GREETING`. Everywhere the letter says `GREETING`, I put in its value: `"Hello, Machine!\n"`. Replaced. (*thump*)

**KAZIM:** Article three: comments. "Prints a greeting on the screen", "4-byte box"… These are for people. They don't go to the machine. (tears off the notes and drops them in the bin) Shredded. (*thump*)

**DENIZ:** (looking at the bin, a little hurt) But I wrote those carefully.

**KAZIM:** They're still in your file, ma'am. I only clean the copy that passes through here.

Kazim points to the very end of the stack of paper: Deniz's own lines, now with a copy hundreds of lines long in front of them.

```text
$ gcc -E hello.c
# 1 "hello.c"
# 1 "/usr/include/stdio.h" 1 3 4
… stdio.h and the headers it pulls in: hundreds of lines …
extern int printf (const char *__restrict __format, ...);
extern int puts (const char *__s);
…
# 6 "hello.c"
int main(void)
{
    int age = 26;
    printf("Hello, Machine!\n");
    printf("%d\n", age);
    return 0;
}
```

**BYTE:** (lamps 11001110) Your twelve-line letter is now eight hundred and twenty-five lines.

**DENIZ:** And it's still C. Not assembly or anything. `GREETING` is gone, the text itself is in its place; the comments are gone.

**KAZIM:** I am not a translator, ma'am. I copy, I replace, I clean. Translation is one floor up.

**DENIZ:** So: preprocessing is the first stage. The `#` lines are handled: the contents of the file in `#include` are copied in, `#define` names are replaced with their values, comments are removed. The result is still C code, only much longer. If I see "No such file", I look at preprocessing.

---

### Scene 6 · THE HARBOR, MAILBOX — EXT. · morning (1.3 · finding the station from the error)

Deniz drops the letter in again. Bell. Waiting. Another slip, this time with a blue stamp.

```text
hello.c: In function 'main':
hello.c:9:5: error: expected ',' or ';' before 'printf'
    9 |     printf(GREETING);
      |     ^~~~~~
```

*(At the bottom of the slip there's another small yellow note: `warning: implicit declaration of function 'prinf'`. Deniz looks at the red stamp first; she'll come back to the yellow one later.)*

**DENIZ:** It's not Kazim this time. It got past him. It doesn't say "No such file".

**BYTE:** Whose handwriting is it, then?

**DENIZ:** "expected ';'"… A grammar complaint. Like saying a sentence is missing its full stop. That's a translator's sentence.

**BYTE:** (11111111) One floor up.

**DENIZ:** So: the words in an error message tell you which station it came from. "expected ;" comes from the compilation stage.

---

### Scene 7 · THE TRANSLATION ROOM — INT. · noon (1.3 · Compilation)

A high-ceilinged room like a library. Dictionaries along the walls. A wide table in the middle; on one side of it, C text, on the other side, line by line, short clipped instructions. The woman at the table looks up without putting down her pen: **DILEK**. A red pen behind her ear, another in her hand.

**DILEK:** (calm, precise) I wrote your slip. Sit.

**DENIZ:** What's wrong with my letter?

**DILEK:** Line eight. You wrote `int age = 26`. There's no semicolon at the end. In C, every statement ends with `;`. I couldn't tell the sentence had ended; only when I reached the next word, `printf`, did I realize something was missing.

**DENIZ:** But the slip points to line nine.

**DILEK:** Because that's where I noticed. The mistake itself is sometimes on the line before. The line number on the slip tells you where to **start looking**, not always the exact spot of the mistake.

Deniz fixes it: `int age = 26;`. Dilek takes the paper and starts translating. With every stroke of her pen, an instruction drops onto the other side of the table.

**DILEK:** I am the **compiler**. I translate preprocessed C code into **assembly**. Assembly is a human-readable way of writing the processor's instructions. Look:

```text
$ gcc -S hello.c
main:
	pushq	%rbp
	movq	%rsp, %rbp
	subq	$16, %rsp         # make room for local variables
	movl	$26, -4(%rbp)     # int age = 26 → write 26 into 4 bytes
	leaq	.LC0(%rip), %rax  # address of the text "Hello, Machine!"
	movq	%rax, %rdi
	call	puts@PLT          # printf(GREETING) → became puts
	movl	-4(%rbp), %eax    # read the age box
	…
	call	printf@PLT
	movl	$0, %eax          # return 0
	leave
	ret
```

**DENIZ:** `int age = 26` has become "write 26 into four bytes". `movl $26`.

**DENIZ:** Wait. I wrote `printf`, and here it says `puts`.

**DILEK:** (a small smile in her eyes) Your `printf(GREETING)` had no percent sign in it; it only printed a plain piece of text and moved to a new line. It has a lighter sibling that does the same job: `puts`. I chose the shorter road without changing the meaning. A translator doesn't translate word for word; she keeps the meaning.

**BYTE:** (whispering to Deniz, 00100100) She won't tell you, but she's secretly proud of that.

**DILEK:** One more note. This is a translation for x86-64 processors. Your Mac uses a processor from another family, ARM; there the instruction names look different. Also, on a Mac, typing `gcc` usually runs clang behind the scenes; the wording on the slips changes a little. But the stations are the same, and so is the order. (The details of assembly are a later topic: "From C to transistors".)

**DENIZ:** So: compilation is the second stage. C code is translated into assembly. Syntax errors like a forgotten `;` are caught here.

---

### Scene 8 · THE FOUNDRY — INT. · afternoon (1.3 · Assembly)

An orange heat. An enormous foundry: assembly lines arrive on a conveyor belt and are poured into moulds; hot, shiny bytes come out of the moulds. Nobody speaks here. Only the roar of the furnaces, the clang of mould lids, the crackle of cooling metal. As each byte is cast, Byte's lamps blink along with it, without meaning to.

**BYTE:** (moved, 11111111) This is… where my kind are born.

**DENIZ:** Who works here? I can't see anyone.

**BYTE:** No translators here, no bureaucrats. There's the **assembler**; it doesn't talk, it casts. Every instruction in assembly has an exact counterpart in machine code. The foundry pours those counterparts into moulds and turns them out: the 0s and 1s the processor actually runs. That's called **machine code**. The result is an **object file**: `hello.o`.

At the end of the belt, a sign blinks: the casting report.

```text
$ gcc -c hello.c
$ objdump -d hello.o
0000000000000000 <main>:
   4:  55                     push   %rbp
   5:  48 89 e5               mov    %rsp,%rbp
   8:  48 83 ec 10            sub    $0x10,%rsp
   c:  c7 45 fc 1a 00 00 00   movl   $0x1a,-0x4(%rbp)
  1d:  e8 00 00 00 00         call   …    ← address of puts: empty
  36:  e8 00 00 00 00         call   …    ← address of printf: empty
  41:  c3                     ret
```

**DENIZ:** `c7 45 fc 1a 00 00 00`. Is that "write 26 into the age box"?

**BYTE:** The very same. These numbers are written in hexadecimal; each pair is one byte. `1a` in hexadecimal means 26. Hexadecimal is a later topic, but you can see the byte itself right now. In my lamps.

> **[PUZZLE · bit]** The byte fresh out of the foundry is still hot. Byte wants to set his lamps to that byte's value: Deniz's age, **26**. Light the lamps.
>
> **Solution:** `00011010`. From the right the values are 1, 2, 4, 8, 16…: 16 + 8 + 2 = 26. The `1a` byte from the foundry is exactly these eight lamps in memory.

**BYTE:** (00011010, then for a moment 11111111) The 26 from your letter is now a byte, like me.

**DENIZ:** And what about those `00 00 00 00`s? Next to the `call` lines.

**BYTE:** That's the thing the foundry doesn't know. Your letter says "call `printf`", but `printf` itself isn't in your letter. Nobody told anyone here where it is. So instead of the address they cast zeros and hang a tag on it: "To be filled in later."

Under the sign, a small list of labels:

```text
$ nm hello.o
0000000000000000 T main     ← T: defined here
                 U printf   ← U: undefined, will come from elsewhere
                 U puts
```

**DENIZ:** So: assembly is the third stage. The assembly is cast into the 0s and 1s the processor runs — machine code; the result is an object file with a `.o` extension. But the addresses of ready-made functions like `printf` are still empty.

---

### Scene 9 · THE DOCKS — EXT. · late afternoon (1.3 · Linking)

Deniz sends the letter once more, and this time runs after it. Through customs (*thump, thump, thump*), through the translation room, through the foundry. When she reaches the docks, a third slip floats down in front of her. A yellow note is pinned to it as well.

```text
hello.c:10:5: warning: implicit declaration of function 'prinf';
              did you mean 'printf'?
/usr/bin/ld: /tmp/ccTRJDZT.o: in function `main':
hello.c:(.text+0x37): undefined reference to `prinf'
collect2: error: ld returned 1 exit status
```

On the docks, at the foot of a huge crane, a big man with grimy arms is closing the lid of a crate: **RIZA**. On the shelves to the side, ready-made parts in numbered drawers: `printf`, `puts`, `strlen`… A sign above the shelves: **C LIBRARY (libc)**.

**RIZA:** (seeing Deniz, relaxed) Ah, you the one looking for someone called "prinf"? Kid, I've combed every shelf three times. No such part.

**DENIZ:** (looks at the slip, then at her letter) `prinf`. A `t` is missing.

**RIZA:** I'm the **linker**. The object file from the foundry comes with addresses left blank. I fill those blanks with the real parts from the library. If I can't find one, I write this on the slip: **undefined reference**. Meaning: "You referred to this name somewhere, but its definition is nowhere to be found."

**DENIZ:** What's `ld`, then? What's `collect2`?

**RIZA:** `collect2` is the foreman who calls me. `ld` is me. If you see `ld returned 1` at the bottom of a slip, that's my signature.

**BYTE:** (showing the yellow note, 00011000) And this note? "warning", "did you mean 'printf'?"

**DENIZ:** That's Dilek's pen. Not the red pen — a yellow note. She noticed it upstairs: "I don't know a function like this; did you mean `printf`?" she asked. But she didn't stop it; she let the letter through.

**RIZA:** She let it through, and I crashed into it. (shrugs) If someone had read the note, I'd never have had to bother.

Deniz fixes it: `printf("%d\n", age);`. The final version of the letter is now:

```c
#include <stdio.h>

#define GREETING "Hello, Machine!\n"

/* Prints a greeting on the screen */
int main(void)
{
    int age = 26;               // 4-byte box
    printf(GREETING);
    printf("%d\n", age);
    return 0;                   // to the operating system: success
}
```

The letter comes back to the docks. Riza opens the `printf` and `puts` drawers, takes out two parts, and fits them into the `00 00 00 00` gaps in the crate. The crane lifts the crate.

```text
$ gcc hello.o -o hello
$ ls -l
  1,624 bytes  hello.o
 16,000 bytes  hello      ← executable
```

**RIZA:** There you go. An **executable**. Now it walks on its own.

> **[PUZZLE · match]** On Riza's table there are four slips and four stations. Match each slip with the station that wrote it.
>
> - `fatal error: stdoi.h: No such file or directory` → Customs house · Kazim (preprocessing)
> - `error: expected ',' or ';' before 'printf'` → Translation room · Dilek (compilation)
> - The job of casting assembly into the 0s and 1s of a `.o` object file → The foundry (assembly)
> - `undefined reference to 'prinf'` → The docks · Riza (linking)
>
> **Solution:** "No such file" comes from preprocessing, "expected ;" from compilation, "undefined reference" from linking. If you know which stage it is, you know where to look for the mistake.

**DENIZ:** So: linking is the fourth and last stage. My object file is joined with the libraries that hold ready-made functions like `printf`; out comes an executable. If the slip says "undefined reference", the linker couldn't find a name.

---

### Scene 10 · THE TRANSLATION ROOM, NOTICE BOARD — INT. · evening (1.4)

Deniz follows the yellow note back to Dilek. On the back wall of the translation room, a huge corkboard Deniz hasn't seen before. Hundreds of yellow notes on it; most are folded shut. A sign above the board: **WATCH LOG**.

**DENIZ:** Why didn't you stop me? You wrote the note, but you let the letter through.

**DILEK:** Because I write two kinds of slips. One is red: an **error**. I can't produce the program; you can't go on until you fix it. The other is yellow: a **warning**. I produce the program, but I tell you "this is most likely wrong".

**DENIZ:** "Most likely wrong", but you do it anyway.

**DILEK:** C doesn't protect you, remember? I do what you say. But take my warnings **as seriously as errors**. A lot of undefined behavior starts out as a warning. These yellow notes are the first signposts on the road to the Fog.

**DENIZ:** (looking at the board) And these? The folded ones?

**DILEK:** I'm also this harbor's night watch. I write down every suspicious thing I see. But unless you ask, I don't read most of them out loud. I let them pass quietly.

**BYTE:** (01010101) I told you at the lighthouse. You have to ask for the notes.

**DILEK:** When you compile, add two flags: `-Wall -Wextra`. They make me read out the watch log. It's called "all", but on its own it isn't all of them; `-Wextra` adds more on top. Together they put most of the suspicious things on the table.

Deniz pauses. From her pocket she takes her old file from the lighthouse, the first version of `score.c`.

```c
#include <stdio.h>

int main(void)
{
    int score;
    printf("%d\n", score);
    return 0;
}
```

**DENIZ:** I compiled this last night without flags. You didn't say a word.

**DILEK:** Ask now.

```text
$ gcc -Wall -Wextra score.c -o score
score.c: In function 'main':
score.c:6:5: warning: 'score' is used uninitialized [-Wuninitialized]
    6 |     printf("%d\n", score);
      |     ^~~~~~~~~~~~~~~~~~~~~
score.c:5:9: note: 'score' was declared here
    5 |     int score;
      |         ^~~~~
```

One of the folded notes on the board opens by itself. On it, the same sentence, in Dilek's handwriting. There's no telling how long it has been hanging there.

**DENIZ:** (quietly) "'score' is used uninitialized." The first trace of the Fog… was a warning. It was there all along.

**DILEK:** I always write. Whether it gets read is up to you.

> **[PUZZLE · multiple choice]** Deniz compiles a file. The screen shows only a message starting with `warning:`, no `error:`. What has happened?
>
> 1. The program wasn't produced; you can't go on without fixing the warning
> 2. The program was produced; but the compiler is saying "this is most likely wrong", and you should take it seriously
> 3. The program was produced and will definitely run correctly; warnings are decoration
> 4. Warnings only stop the program from being produced when you write `-Wall`
>
> **Solution:** 2. An error stops the program from being produced; a warning doesn't, but it tells you something is most likely wrong. In C, a lot of UB starts as a warning; that's why warnings are taken as seriously as errors.

**DENIZ:** So: an error is when the compiler can't produce the program. A warning is when the program is produced but the compiler says "this is most likely wrong". I turn warnings on with `-Wall -Wextra` and take all of them seriously.

---

### Scene 11 · THE DOCKS AND CLOCK'S TOWER — EXT. · night (1.3 · the executable)

Night. Harbor lights. Deniz and Byte, at the end of the docks, watch the crate the crane lifted being carried away. The crate is carried toward a dark structure: a giant tower reaching for the sky, a steady light pulsing from within. **CLOCK**.

Clock doesn't speak. But as they get closer, a sound can be heard: not a tick-tock, a hum. The individual steps are so fast they've merged into a single note. Lights on the tower's surface blink row by row, like a wave.

**BYTE:** (whispering, 00111100) The processor. Takes billions of steps per second. It carries out the instructions in your letter, the bytes cast in the foundry, one by one.

**DENIZ:** Can we meet him?

**BYTE:** He doesn't talk. He only takes orders. But he sends his regards.

A tall arched gate appears at the foot of the tower. Beside the gate, in shadow, a figure in a long coat; face not visible. The crate is taken in through the gate.

```text
$ ./hello
Hello, Machine!
26
```

Clock's lights hold steady for a moment. Then the figure at the gate drops a small card toward the ground.

**GATEKEEPER:** (low, formal voice) Status code: zero. Received.

```text
$ echo $?
0
```

**DENIZ:** Zero… `return 0`. The thing I wrote at the end of the letter.

**BYTE:** (11111111) Success. The operating system opened your program, then closed it and received the result.

Cut to: **DENIZ'S ROOM — INT. · night.** The empty room. On the screen, two lines in the terminal: `Hello, Machine!` and `26`. Footsteps approach down the hallway, the door opens a crack; a strip of light falls inside. Nobody can be seen. The door slowly closes.

> **[PUZZLE · order]** Put the letter's journey in order, from start to finish.
>
> 1. Source code (`hello.c`)
> 2. Preprocessing (customs house: `#` lines)
> 3. Compilation (translation room: assembly)
> 4. Assembly (foundry: machine code, `.o`)
> 5. Linking (docks: joining with libraries)
> 6. Executable (`./hello`)
>
> **Solution:** The order above. Each station takes the output of the one before it; that's why the first mistake stops the letter right there, and the later stations never see it.

**DENIZ:** So: source code, preprocessing, compilation, assembly, linking, executable. It came back three times because each time it only got as far as the next station.

---

### Scene 12 · THE HARBOR — EXT. · night, late (1.3 · season thread)

Deniz sits at the foot of the mailbox. She opens her notebook to a new page: three slips, stuck side by side. Under each one she writes the station's name. She doesn't put a **?** in the margin.

**DENIZ:** Do you think my folks saw it?

**BYTE:** A light came on. A door opened. (00011010, lingering for a moment on the number of her age) I think someone looked.

From the direction of the gate, a voice: two people saying the same sentence at the same time. One deep, one thin. *"I'm main."* Then a third voice, polite and resonant: *"No. I'm Main."* Somehow you can hear that "M" as a capital letter.

Deniz and Byte look at each other.

**DENIZ:** There's a problem at the gate.

**BYTE:** (10000001) There's always a problem at the gate.

---

### Remember this

- C is a compiled language: the source code is translated once before it runs. The road is: source code → preprocessing → compilation → assembly → linking → executable.
- Lines starting with `#` are handled before the compiler, by the preprocessor: `#include` copies a file in, `#define` replaces a name with its value, comments are removed.
- Error messages tell you which stage they came from: "No such file" from preprocessing, "expected ;" from compilation, "undefined reference" from linking.
- An error stops the program from being produced; a warning doesn't, but it says "this is most likely wrong".
- Always turn warnings on (`-Wall -Wextra`) and take them as seriously as errors: a lot of UB first shows up as a warning.

### Next time

At the Main Gate, two people make the same claim: "The program starts with me." A third has written his name with a capital letter, and nobody recognizes him. The Gatekeeper holds a card: 0 or 1? At a gate where nobody gets in without an introduction card, Deniz will learn how a single semicolon can break a line. **Episode 3 · The Stranger at the Gate.**
