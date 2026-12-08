## Episode 3 · The Stranger at the Gate

*Logline:* When Deniz's program reaches the Main Gate, two "real mains" are waiting there, plus an impostor who writes his name with a capital letter; Deniz has to work out who is allowed to open the gate, which number the program leaves with the Gatekeeper, and why that number is 0.

*Topics:* The structure of a C program: 2.1 `main` · 2.2 `return 0;` · 2.3 Header files and `#include` · 2.4 Preprocessor directives · 2.5 Statements, semicolons and blocks · 2.6 Comments · 2.7 Case sensitivity

---

### Scene 1 · THE MAIN GATE — EXT. · night (Cold open)

Where the docks end, a stone arch rises. On top of the arch, in iron letters, a single word: `main`. In front of the gate stands a figure like a lamp sleeping on its feet, the GATEKEEPER: long coat, a thick ledger in hand, "Status Codes" written on its spine. On the dock side of the gate, RIZA is holding two men by the arms. Both men wear the same navy jacket; both name badges say the same thing: `main`.

**MAIN (1):** Open the gate. The program starts with me.

**MAIN (2):** Not with him, with me. I come from `b.c`, my papers are in order.

**RIZA:** (tired) Both your papers are in order, that's exactly the problem. This program can't have two entrances.

Riza unrolls the scroll of paper on his arm; the letters gleam in the light:

```
/usr/bin/ld: /tmp/ccrBrgvv.o: in function `main':
b.c:(.text+0x0): multiple definition of `main'; /tmp/cc1FNh4Z.o:a.c:(.text+0x0): first defined here
collect2: error: ld returned 1 exit status
```

Along the dock road come DENIZ and, in her palm, BYTE. In Deniz's hand, a new sealed package: a small program she wrote to get through the gate, `gate`.

**DENIZ:** Who are they? Twins?

**BYTE:** (lamps blinking fast, `10101010`) Not twins. Two separate `main`s from two separate files. One from `a.c`, the other from `b.c`.

**GATEKEEPER:** (without opening the ledger) When I open a program, I call one single person. Their name is written on my list: `main`. If two people show up, whom do I call?

At that moment a third shadow appears on the dock side. His badge says, with a capital letter: `Main`. He politely takes off his hat.

**MAIN (capital M):** Good evening. I trust you'll be opening the gate for me.

The Gatekeeper lowers his glasses. He looks at one letter. For a long time.

**[TITLE SEQUENCE]** *A green cursor blinks on a black screen. The sounds of the docks, a creaking crane, Clock's deep tick-tick in the distance. The cursor types four letters: `main`. Then parentheses, curly braces. The title appears: C: THE MACHINE'S LANGUAGE — Episode 3: The Stranger at the Gate.*

---

### Scene 2 · ARCHIVE — INT. · black and white (A program's last word)

Black-and-white footage: computers the size of wardrobes, teletype terminals, paper tape. Voice-over: the ARCHIVIST.

**ARCHIVIST:** The early 1970s. At Bell Laboratories, the UNIX operating system is growing. In the summer of 1973, the UNIX kernel is largely rewritten in C.

**ARCHIVIST:** In UNIX, programs are small and do one job each; when one finishes, the next begins. For this chain to work, it becomes a tradition that every program leaves a small number behind when it ends: the **exit status**. The shell, the program that runs commands, looks at this number.

**ARCHIVIST:** The tradition is this: 0 means "no problem". Any number other than zero means "something happened". The terminal you use on Linux and macOS today still carries this tradition.

The footage changes: 1978, a thin book with a white cover. A big blue "C" on the cover.

**ARCHIVIST:** In 1978, Brian Kernighan and Dennis Ritchie's *The C Programming Language* is published; programmers call it K&R, after its authors' initials. The book's first program prints "hello, world". In those years, `main` could be written without `int` in front and without a `return` at the end; a type that wasn't written was assumed to be `int`.

**ARCHIVIST:** In 1989 ANSI, and in 1990 ISO, standardize C. C99, in 1999, changes two things: declaring something without writing its type is no longer accepted; and a privilege is added for `main` alone: if no `return` is written at the end of `main`, `return 0;` is assumed.

---

### Scene 3 · ARCHIVE — INT. · black and white (The return of the two slashes)

Paper tape, punched cards. On the screen, a slash and a star: `/*`.

**ARCHIVIST:** In B, C's ancestor, comments opened with `/*` and closed with `*/`. C took this over as it was.

**ARCHIVIST:** In BCPL, B's own ancestor, there was a `//` comment that ran to the end of the line. C didn't adopt it. Years later C++ brought the two slashes back; and in 1999, with the C99 standard, C officially accepted `//` as well.

The footage gains colour and returns to the harbor.

**ARCHIVIST:** So some of the rules Deniz will see tonight date from the 1970s, and some from 1999. The gate is old. The lock is new.

---

### Scene 4 · THE MAIN GATE — EXT. · night (Act 1: One gate, one key)

In front of the gate. Riza is still holding the two `main`s. The Gatekeeper opens his ledger.

**DENIZ:** I don't get it. They're both written correctly. Both are `int main(void)`. What's the problem?

**GATEKEEPER:** When I run a program, the first thing I do is call `main`. It is the program's **entry point**. A program has exactly one.

**BYTE:** A building can have two main entrances, but a program can't. When the Gatekeeper asks "who takes the first step?", he needs to hear one answer.

**DENIZ:** And why is Riza the one holding this fight? Didn't anyone ask Dilek?

**RIZA:** Dilek translated each file separately. `a.c` is spotless on its own, so is `b.c`. I'm the first one who put the two side by side. When the same name turned up twice, I stopped.

Deniz looks at Riza's scroll; her finger follows the line "multiple definition of `main`".

> **[PUZZLE · multiple choice]** The Gatekeeper asks: "Which station caught this fight between two `main`s?"
> a) Kazim (preprocessing) · b) Dilek (compilation) · c) Riza (linking) · d) The Gatekeeper (at run time)
> **Solution:** c. Each `.c` file is compiled separately, and each one is valid on its own. The clash between two `main`s only shows up when the pieces are joined. "multiple definition" is the linker's (`ld`) sentence; the program itself is never created, so it can't even reach the Gatekeeper. (To Deniz, if she picks d, Byte says: "A reasonable thought; but the file was never produced, so how could it reach the gate?")

**DENIZ:** So: a program has one `main`, because the operating system starts the program from one single place. If there are two, the linker can't choose which one is the start, and the program is never created.

**RIZA:** (lets go of the two `main`s; both fade into the fog and vanish) You two can meet up in some other project.

---

### Scene 5 · THE MAIN GATE — EXT. · night (The capital-letter man)

The polite man, `Main`, is still waiting. The Gatekeeper flips through his list.

**MAIN (capital M):** No problem, surely? I'm the only one.

**GATEKEEPER:** You may be the only one. But your name isn't on the list.

**DENIZ:** How can it not be? His name is Main. The list says main. Same word.

**BYTE:** (lamps `00000001`, as if embarrassed; then pulls himself together) Same word to you. Not to C. C is **case-sensitive**. `main` and `Main` are two different names, and so are `printf` and `Printf`.

Riza holds out a new scroll. From a file that looks a lot like Deniz's program:

```c
#include <stdio.h>

int Main(void)
{
    printf("Open the gate.\n");
    return 0;
}
```

```
/usr/bin/ld: /usr/lib/gcc/x86_64-linux-gnu/13/../../../x86_64-linux-gnu/Scrt1.o: in function `_start':
(.text+0x1b): undefined reference to `main'
collect2: error: ld returned 1 exit status
```

**DENIZ:** Wait. "In function `_start`". Who's `_start`?

**GATEKEEPER:** My assistant. A detail from a later topic, but since you asked: when I open a program, a small piece of startup code called `_start` runs first, and it calls `main`. The linker looks at the list in `_start`'s hand and can't find anyone named `main`.

**RIZA:** "undefined reference" is my sentence. Means I couldn't find it.

**DENIZ:** And why didn't the compiler say anything? Dilek gets involved in everything.

**BYTE:** Because writing a function called `Main` is allowed. To Dilek, it's an ordinary function that follows the rules. The problem is that the program has no `main` at all, the one that's the starting point. Only linking can notice that.

> **[PUZZLE · faulty line]** In the file on Riza's scroll, which line is the problem, and why?
> ```c
> #include <stdio.h>
>
> int Main(void)
> {
>     printf("Open the gate.\n");
>     return 0;
> }
> ```
> **Solution:** Line 3. `Main` is written with a capital letter; since C is case-sensitive, this isn't `main`. Because the program has no `main`, the linker says "undefined reference to `main`". Keywords and standard functions are always lowercase.

**DENIZ:** So: C reads letters one by one. `Main` isn't even `main`'s sibling; he's someone else.

`Main` puts his hat back on, turns, and walks into the fog. The iron letters beside the gate tremble for a moment: `main`.

---

### Scene 6 · THE MAIN GATE — INT. · night (The gate form)

The Gatekeeper's booth. A form hangs on the wall. Deniz sets her own package, `gate`, on the table. The Gatekeeper reads the form.

**GATEKEEPER:** `int main(void)`. Good. The form has three boxes. First: what will you leave behind on the way out? `int`, an integer. Second: your name? `main`. Third: what are you bringing with you? `void`. Nothing.

**DENIZ:** In the examples I see, it's always `int main()`. Empty parentheses. Doesn't that mean "nothing" too?

**BYTE:** Close, but not the same. Up to C17, empty parentheses don't mean "nothing", they mean "**unspecified**". In other words, the form was left blank. Nobody checks it.

Byte puts on a little show with his lamps: an imaginary screen appears in front of Deniz.

```c
#include <stdio.h>

int greet()
{
    return 7;
}

int main(void)
{
    printf("%d\n", greet(1, 2, 3));
    return 0;
}
```

**BYTE:** `greet` is written with empty parentheses, but I'm handing it three things. Let's compile it with `gcc -std=c17 -Wall -Wextra`.

The screen stays silent. No error, no warning. Deniz frowns.

**DENIZ:** It didn't say anything.

**BYTE:** That's the point. Empty parentheses mean "don't check". And the standard doesn't say what a call like this, with the wrong number of parameters, will do.

Outside the window, far off, the Fog creeps a finger's width closer to the shore. It doesn't speak. It waits.

**DENIZ:** (whispering) The Fog.

**BYTE:** Now let's write `(void)`.

```
void.c: In function 'main':
void.c:10:20: error: too many arguments to function 'greet'
   10 |     printf("%d\n", greet(1, 2, 3));
      |                    ^~~~~
void.c:3:5: note: declared here
    3 | int greet(void)
      |     ^~~~~
```

**BYTE:** `(void)` says: "no parameters at all." Now Dilek can check, and she shuts the door before it opens onto the Fog. From C23 on, empty parentheses mean the same thing; but you're learning C17, so `(void)` is more correct.

**DENIZ:** So `main` never takes anything from outside?

**GATEKEEPER:** It can. There's a second form that takes information from the command line: `int main(int argc, char *argv[])`. But those starred things are pointers. I'll explain when you get to them.

**DENIZ:** So: in the pattern `int main(void)`, `int` says I'll return an integer to the operating system, and `(void)` says I take nothing from outside. In C17, `()` means "unspecified", and the compiler doesn't check.

---

### Scene 7 · THE PROCESSOR — INT. · night (Act 2: The gate opens)

The Gatekeeper breaks the seal. The arch lights up; behind the gate, a giant hall: CLOCK. A giant rising to the dome, face not visible; a rhythmic light in his chest. The Gatekeeper says a name: "main". Clock's light speeds up; the hall fills with billions of tiny clicks per second.

The lines Deniz wrote glow in the air one at a time, each one as the last finishes:

```c
#include <stdio.h>

int main(void)
{
    printf("Through the gate.\n");
    return 0;
}
```

Writing falls onto the wall: `Through the gate.` Then Clock's light slows, as if going out. The `return 0;` line turns into a bright token the size of a palm and drops into the small box in front of the Gatekeeper. Click.

**GATEKEEPER:** (writing in his ledger) `gate`. Status: 0.

**DENIZ:** What's that token?

**BYTE:** `return` ends the function and gives a value back. The value returned from `main` is left with the Gatekeeper — the operating system. It's also called the **exit code**. Want to see it?

A terminal opens in front of Deniz. Byte whispers: "`echo $?` shows the exit code of the last program that ran."

```
$ ./gate
Through the gate.
$ echo $?
0
```

---

### Scene 8 · THE MAIN GATE — INT. · night (Why zero?)

The booth. Deniz picks up the token and turns it over. On one side: 0.

**DENIZ:** Wait. Something's upside down for me. Zero is success? Doesn't zero mean "none"? It sounds like "no success".

**GATEKEEPER:** Good question. I don't look at this token and ask "did you win?". I ask "**how much trouble is there?**"

**BYTE:** There's only one way for a job to go right: nothing goes wrong. There are a hundred ways for it to go wrong: file missing, no permission, out of memory... One number is set aside for the one piece of good news: 0. All the other numbers are free to describe different kinds of bad news.

**DENIZ:** So 0 is like "number of problems: zero".

**GATEKEEPER:** Exactly. If the program returns 1, I understand "there was a problem". Usually 1 is used; some programs give different numbers for different problems.

**DENIZ:** But elsewhere 0... (stops) Never mind, I'll ask about that later.

**BYTE:** (lamps `00001111`, like keeping a secret) That's another gate's business. We'll go there too, in Season 2. At this gate, 0 isn't a yes-or-no; it's a count.

```
$ ./one
Something went wrong.
$ echo $?
1
```

**GATEKEEPER:** One more thing. Instead of writing `0` and `1`, there are readable names too. Bring `<stdlib.h>` and it gives you two labels: `EXIT_SUCCESS` and `EXIT_FAILURE`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    printf("A readable no.\n");
    return EXIT_FAILURE;
}
```

```
$ ./exitf
A readable no.
$ echo $?
1
```

**DENIZ:** So: if `main` returns 0 it means "finished successfully"; if it returns something other than 0 (usually 1) it means "there was a problem". It isn't a true-or-false answer, it's a problem report.

---

### Scene 9 · THE MAIN GATE — INT. · night (The one-byte box)

The Gatekeeper shows Deniz the token box. There are eight tiny windows on top of it. Byte climbs onto the box and studies it as if looking in a mirror.

**BYTE:** This box... looks like me.

**GATEKEEPER:** A detail from a later topic: on Linux and macOS, the shell sees only the last 8 bits of the exit code. My box is a single byte. From 0 to 255.

**DENIZ:** What if I return 256?

**GATEKEEPER:** It doesn't fit in eight windows. The part that overflows doesn't get into the box; the box is left with 0.

```
$ ./r256
$ echo $?
0
```

**DENIZ:** That's dangerous. 256 was a problem, but the box says "no problem".

**BYTE:** That's why you keep exit codes small. Usually 0 and 1 are enough.

> **[PUZZLE · bit]** A program ended with `return 42;`. Which lamps light up in the Gatekeeper's one-byte box? Light Byte's lamps so they show 42. (Start: all off.)
> **Solution:** `00101010` (32 + 8 + 2 = 42). In the terminal, `echo $?` shows 42 as well:
> ```
> $ ./r42
> $ echo $?
> 42
> ```

**DENIZ:** So: the exit code is a small number that goes into the Gatekeeper's ledger. On Linux it has to fit in a single byte.

---

### Scene 10 · THE PROCESSOR — INT. · night (The forgotten last word)

Clock's hall. A second package has arrived; a test Deniz wrote. The lines glow in the air; after the last line, no token drops.

```c
#include <stdio.h>

int main(void)
{
    printf("No return here.\n");
}
```

**DENIZ:** There's no `return`. What will drop into the box? Maybe nothing. Maybe garbage.

> **[PUZZLE · output]** This program is compiled with `gcc -std=c17 -Wall -Wextra` and run, then `echo $?` is typed. What appears in the terminal?
> a) `No return here.` followed by an unpredictable number · b) `No return here.` followed by `0` · c) It doesn't compile: an "expected return" error · d) `No return here.` followed by `1`
> **Solution:** b. Since C99 there has been a special rule **for `main` only**: if you don't write `return` at the end of `main`, the compiler assumes `return 0;`. The real output:
> ```
> $ ./noret
> No return here.
> $ echo $?
> 0
> ```

The token drops. Click. On it: 0.

**DENIZ:** Does this rule apply to every function?

**BYTE:** No. It's a `main` privilege. Forget `return` in another `int` function and you get a faulty result. Look, even Dilek is wincing:

```c
#include <stdio.h>

int seven(void)
{
    printf("Seven computed.\n");
}

int main(void)
{
    printf("%d\n", seven());
    return 0;
}
```

```
forgot.c: In function 'seven':
forgot.c:6:1: warning: control reaches end of non-void function [-Wreturn-type]
    6 | }
      | ^
```

**BYTE:** "Control reaches the end of a function that should return a value." `seven` promised to hand back a number, but it ended without leaving anything. If `main` tries to use the value that comes back from those empty hands...

A thin strip of Fog seeps in under the door of the hall.

**DENIZ:** ...the Fog.

**BYTE:** If a warning shows up, take it seriously. A lot of undefined behavior first shows up as a warning.

**DENIZ:** So: assuming 0 when `return` isn't written is special to `main`. In other `int` functions, I have to write the `return` myself.

---

### Scene 11 · THE CUSTOMS HOUSE — INT. · before dawn (Act 3: Introduction cards)

To understand how the program ran so smoothly, Deniz and Byte go back to the harbor. KAZIM's customs booth. The walls are covered in drawers, each with a label: `stdio.h`, `stdlib.h`, `math.h`... Kazim is brewing tea.

**KAZIM:** You again? Your package left, and got through the gate too, I hear.

**DENIZ:** It got through, but there's something I didn't understand. Where is `printf` itself? When I write `#include <stdio.h>`, did you bring `printf`?

**KAZIM:** (takes a card the size of a business card out of a drawer) No. This is what I brought: an introduction card. It says the name, what it takes, what it returns. No body. The body is in the library, in Riza's warehouse.

**BYTE:** A **header file** (extension `.h`) is a deck of these cards. Inside are the functions' **declarations** (name, what it takes, what it returns). The function itself, its body, is in the library.

**DENIZ:** Why is the card necessary? Riza finds it and links it in the end anyway.

**KAZIM:** Ask Dilek. She reads the text from top to bottom. Before she uses a name, she wants to know who she's talking to.

The scene slides over: the translation room, DILEK at her desk. In front of her, a file with no card.

```c
int main(void)
{
    printf("Hello\n");
    return 0;
}
```

**DILEK:** (making a note in red pen) Who is this `printf`? I don't know them. How many values they take, what they return, I don't know. I can't check.

```
noinc.c: In function 'main':
noinc.c:3:5: warning: implicit declaration of function 'printf' [-Wimplicit-function-declaration]
    3 |     printf("Hello\n");
      |     ^~~~~~
noinc.c:1:1: note: include '<stdio.h>' or provide a declaration of 'printf'
  +++ |+#include <stdio.h>
    1 | int main(void)
noinc.c:3:5: warning: incompatible implicit declaration of built-in function 'printf' [-Wbuiltin-declaration-mismatch]
```

**DILEK:** Look, even my note says it: "include `<stdio.h>`." If I had the card, I could check whether you're passing the right number and the right types of values.

**DENIZ:** So: a header file is an introduction. The compiler has to know a function before calling it; the card makes that possible, while the body stays in the library.

---

### Scene 12 · THE CUSTOMS HOUSE — INT. · before dawn (Angle brackets or quotes?)

Kazim's booth. There are two doors: one marked `< >`, opening onto the state archive; the other marked `" "`, opening onto a small room behind the booth: Deniz's project folder.

**KAZIM:** You can place an order two ways. Say `#include <file.h>` and I go straight to the system's standard folders, the state archive. That's where the standard library is.

**KAZIM:** Say `#include "file.h"` and I look in your folder first. That's for headers you wrote yourself.

**DENIZ:** And if the file doesn't exist?

Kazim shrugs and hands over a sheet of paper:

```
nof.c:1:10: fatal error: map.h: No such file or directory
    1 | #include "map.h"
      |          ^~~~~~~
compilation terminated.
```

**BYTE:** "No such file" — preprocessing's sentence. Remember from last time: an error message tells you which station it came from.

The drawers on the wall glow. Deniz opens one; there are cards inside. Byte reads the labels.

> **[PUZZLE · match]** Kazim's drawers are mixed up. Match each header file with the card inside it.
> `<stdio.h>` ↔ `printf` · `<stdlib.h>` ↔ `EXIT_FAILURE` · `<math.h>` ↔ `sqrt` · `<limits.h>` ↔ `INT_MAX` · `<stdbool.h>` ↔ `bool`
> **Solution:** As above. `<stdio.h>` is for input/output, `<stdlib.h>` for general utilities and ending the program, `<math.h>` for maths, `<limits.h>` for the limits of types, `<stdbool.h>` for `bool`, `true`, `false`. There are three more drawers: `<string.h>` for string operations (`strlen`), `<ctype.h>` for character tests, `<stdint.h>` for exact-size types (`int32_t`).

**DENIZ:** So: `< >` searches the system's folders, for the standard library. `" "` searches my folder first, for my own headers.

---

### Scene 13 · THE CUSTOMS HOUSE — INT. · morning (Whose job is the semicolon?)

Kazim sets a package on the counter. On the label: `#include <stdio.h>;`. Kazim raises an eyebrow.

**KAZIM:** What's this semicolon at the end?

**DENIZ:** I think I learned that every line ends with `;`.

**KAZIM:** Every **statement** ends with one. This isn't a statement. Lines that start with `#` are **preprocessor directives**. They're not C code; they're instructions given to me, not to Dilek. I read them before compilation.

```
nv.c:1:19: warning: extra tokens at end of #include directive
    1 | #include <stdio.h>;
      |                   ^
```

**KAZIM:** "Something extra at the end of the directive." I let it go this time, but my lines don't get a `;` at the end. The two directives you'll see most often are `#include` (add a file) and `#define` (define a name). I'll tell you about `#define` another day; long story.

**BYTE:** A statement is a single instruction given to the computer; like the full stop at the end of a sentence, it ends with `;`. Kazim's lines aren't sentences, they're shipping instructions.

**DENIZ:** So: `#` lines are instructions that run before the compiler. They don't end with `;`; statements do.

---

### Scene 14 · THE TRANSLATION ROOM — INT. · morning (A one-line program)

Dilek's desk. Out of habit from Python, Deniz has indented her code meticulously. Dilek pulls out a page: the same program, on a single line.

```c
#include <stdio.h>
int main(void){printf("One line.\n");return 0;}
```

**DILEK:** I translated this too. It works.

```
$ ./oneline
One line.
```

**DENIZ:** No indentation at all. In Python this would crash.

**DILEK:** I don't look at spaces or line breaks. For me, a **block**'s boundaries are drawn by `{` and `}`. A function body is a block. And after a closing `}` there's usually no `;`.

**BYTE:** Indentation is for people. To Dilek it means nothing, but tomorrow you'll be the one reading this code. It's essential for readability.

**DENIZ:** So: in Python indentation decides the block, in C `{}` decides it. Indentation is for my eyes.

---

### Scene 15 · THE CUSTOMS HOUSE — INT. · morning (The bin)

Next to Kazim's counter, a big bin. Deniz's program has handwritten notes in it. Kazim opens the package and tears the notes off one by one, dropping them in the bin.

```c
// Note to the Gatekeeper: all is well.
int main(void)
{
    /* We return 0, because
       0 means no problem. */
    return 0; // success
}
```

**DENIZ:** My notes! I wrote those.

**KAZIM:** You wrote them for yourself. They're no use to Dilek. Look, this is the package that goes to her:

```
int main(void)
{
    return 0;
}
```

*(This output is real: `gcc -E -P comment.c`, which runs only preprocessing, before compilation.)*

**BYTE:** A **comment** is a note written for people, which the compiler ignores. There are two kinds: `//` runs to the end of the line; you saw in the archive that it came with C99. `/* ... */` can span several lines.

Kazim opens another package. This time his face changes.

> **[PUZZLE · faulty line]** In this program, which line does Dilek stop at, and why?
> ```c
> #include <stdio.h>
>
> int main(void)
> {
>     /* Outer note
>        /* inner note */
>        this is no longer a comment */
>     printf("Hello\n");
>     return 0;
> }
> ```
> **Solution:** Line 7. `/* */` can't be nested: when Kazim sees the first `*/`, he ends the comment (at the end of line 6). "this is no longer a comment */" goes to Dilek as C code:
> ```
> nested.c:6:8: warning: "/*" within comment [-Wcomment]
> nested.c:7:8: error: unknown type name 'this'
> ```

**KAZIM:** Don't put a note inside a note. The moment I see the first closing mark, I bring out the scissors.

**DENIZ:** So what makes a good note?

**KAZIM:** Don't write `return 0; // return 0`; the code already says that. Write not **what** it does, but **why** it's done that way. Something like "We return 0 because the shell checks whether this program succeeded."

**DENIZ:** So: the preprocessor removes comments; the compiler never sees them. `/* */` doesn't nest; the first `*/` ends it. A good comment explains the "why".

---

### Scene 16 · THE MAIN GATE — EXT. · sunrise (The line in the ledger)

Deniz and Byte return to the gate. The Gatekeeper is about to close his ledger. Deniz glances at the last page and stops at one line.

In the ledger, the same program name, one under another, every night:

```
tenant   status: 0
tenant   status: 0
tenant   status: 112
tenant   status: 0
tenant   status: 64
```

**DENIZ:** This program is the same every night. Same code. But the number it leaves keeps changing.

**GATEKEEPER:** I write down what's left. I don't know why it changes.

**BYTE:** (his lamps slowly go out; then a single lamp remains, trembling) This program's address... is on Memory Street.

**DENIZ:** Your street.

**BYTE:** My street.

Beyond the gate, a long slope lined with streetlamps. Between the lamps, a thin, low Fog.

**DENIZ:** Then that's where we're going.

---

### Remember this

- A program starts at `main`, and a program has exactly one `main`. `int main(void)` is the most correct form; in C17, `()` means "unspecified".
- `return 0;` means "finished successfully"; a value other than 0 (usually 1) reports a problem. `EXIT_SUCCESS` and `EXIT_FAILURE` (`<stdlib.h>`) are readable alternatives. Assuming 0 when `return` isn't written applies to `main` only.
- `#include` introduces functions to the compiler: the header file carries declarations, the body is in the library. `< >` is for system folders, `" "` for your own folder.
- `#` lines don't end with `;`; statements do.
- Blocks are decided by `{}`, not by indentation. Indentation is for people.
- The preprocessor removes comments; `/* */` doesn't nest. C is case-sensitive: `Main` is someone else.

### Next time

*Memory Street. Numbered doors, houses with eight lamps each. Byte stands in front of his home for the first time in years.* "Every house here is a single byte." *We see a family renting four houses at once, and a house believed to be empty that still holds the previous tenant's belongings. Fog seeps out from under a door.* "Nobody cleaned this house, Deniz. C doesn't clean."

**Episode 4 · The Numbered Street**
