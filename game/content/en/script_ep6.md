## Episode 6 · The Floating Point (Season Finale)

*At the bazaar's jeweler, cents go missing; at the ID office, every letter carries a number; the scale knows everything before the program even runs. Deniz finally learns what the Fog is, solves the secret of the two different numbers from the pilot, and goes home with `return 0;`.*

**Topics:** 4.5 Decimal numbers: `float` and `double` · 4.6 `char` and characters · 4.7 Escape sequences · 4.8 The `sizeof` operator · 4.9 `void`

---

### Scene 1 · THE TYPE BAZAAR · THE FLOATING-POINT JEWELER — INT · morning (Cold open)

The far corner of the bazaar. A glass-fronted shop with warm light. On the counter, a brass scale; small displays are fitted to the edges of its pans. A sign on the wall: **FLOATING POINT · WE WEIGH THE VERY LARGE AND THE VERY SMALL**.

Deniz and Byte come in. Byte's lamps are pale in the morning light: `00100100`.

A pinch of gold dust weighing 0.1 grams goes onto the left pan. The display: `0.1`. Next to it, 0.2 grams. The display: `0.2`. On the right pan, as a calibration weight, a 0.3-gram ingot.

The scale doesn't balance. The needle drifts to the left, barely visibly, and trembles.

**DENIZ:** 0.1 plus 0.2. I learned this in primary school. Why isn't it balanced?

**BYTE:** The jeweler tries the same thing every morning. Same result every morning. That's how the cents go missing.

In the ledger behind the counter, in red ink:

```
0.1 + 0.2 = 0.30000000000000004
```

**DENIZ:** Where did the 4 at the end come from?

**BYTE** (lamps at `01000000`)**:** This shop's secret. And the season's last case.

---

### Opening titles

*A decimal point appears on a black screen. It slides right, slides left; as it slides, the digits next to it grow and shrink, but the number of digits never increases. A thin mist rises behind the point. Title: **C: The Machine's Language** · Episode 6 · Season Finale · **The Floating Point**.*

---

### Scene 2 · ARCHIVE — INT · black and white (The search for a common language)

Archive footage: punched-card machines from different makers, teletype machines, terminals lined up side by side.

**ARCHIVIST (V.O.):** Before the 1960s, every computer maker encoded letters with its own numbers. One machine's "A" was another machine's meaningless symbol.

Footage: a typewriter key, close up.

**ARCHIVIST (V.O.):** In 1963, the American standards body published ASCII: a table giving shared numbers to letters, digits and symbols. With the 1967 revision, the table took the form we know today, and lowercase letters found their place. Capital A became 65, lowercase a 97, the digit zero 48.

The footage changes: calculators and personal computers of the 1980s.

**ARCHIVIST (V.O.):** Decimal numbers were in the same disarray. Every maker stored floating-point numbers in its own format; the same calculation could give two different results on two machines. In 1985 the IEEE 754 standard was published. Today almost every processor uses the IEEE 754 formats: 4 bytes for `float`, 8 bytes for `double`.

Final footage: a world map covered in different alphabets.

**ARCHIVIST (V.O.):** ASCII covered only English letters. UTF-8, designed in 1992, encodes all the world's writing while keeping ASCII characters at a single byte; the rest get two, three or four bytes. Ç, ş and ğ are in that second group.

**DENIZ:** So every letter in my name is in ASCII. But if I wrote "Deniz'in şehri Bodrum" — Turkish for "Deniz's city is Bodrum" — the ş wouldn't fit in a single box.

**BYTE:** You'll see when we get to the ID office.

---

### Scene 3 · THE FLOATING-POINT JEWELER — INT · morning (Act 1: Why can't 0.1 be written exactly?)

Deniz leans toward the scale's display. Byte opens the panel behind it: inside, the 64 lamps where `0.1` is actually stored blink on and off.

**BYTE:** A question for you. Divide 1 by 3 and write it in decimal.

**DENIZ:** 0.3333... It never ends. I'd have to cut it off somewhere.

**BYTE:** There you go. The computer keeps numbers in binary. In the same way that you can't write 1/3 exactly, it can't write 0.1 exactly in binary. It cuts it off somewhere. Where it cuts, a tiny crumb is left over.

The real values, read from behind the panel, appear on the display:

```
0.1  stored as:      0.1000000000000000055511151231257827...
0.2  stored as:      0.2000000000000000111022302462515654...
0.1 + 0.2 result:    0.3000000000000000444089209850062616...
0.3  stored as:      0.2999999999999999888977697537484345...
```

*(Machine detail, a later topic: the values were verified with python in the IEEE 754 `double` format. In memory, the result of `0.1 + 0.2` is stored as `3FD3333333333334` and `0.3` as `3FD3333333333333`: of the 64 bits, only the very last ones differ.)*

**DENIZ:** The sum is a little above, and 0.3 itself is a little below. They don't land in the same box.

**BYTE:** Let's ask a C program. `==` gives `1` if two values are equal, `0` if not.

```c
#include <stdio.h>

int main(void)
{
    double a = 0.1;
    double b = 0.2;
    double sum = a + b;
    printf("%d\n", sum == 0.3);
    return 0;
}
```

Real output (`gcc -std=c17 -Wall -Wextra`):

```
0
```

**DENIZ:** Zero. Not equal.

**BYTE:** That's why the rule is: don't compare two decimal numbers with `==`. Instead, you check whether the difference between them is smaller than a very small number. Doing that measurement in code needs conditions; that's a job for Season 2.

**DENIZ:** So: 0.1 can't be written exactly in binary, so `0.1 + 0.2` doesn't come to exactly `0.3`. Don't compare decimal numbers with `==`.

> **[PUZZLE · output]** What does this program print?
> ```c
> double sum = 0.1 + 0.2;
> printf("%d\n", sum == 0.3);
> ```
> A) 1 · B) 0 · C) 0.3 · D) It doesn't compile
> **Solution:** B) 0. `0.1` and `0.2` can't be written exactly in binary; their sum isn't bit-for-bit the same as the value stored for `0.3`. This is not undefined behavior: it prints 0 every time.

---

### Scene 4 · THE FLOATING-POINT JEWELER · THE BACK ROOM — INT · noon (Act 1: Two scales)

Two scales in the back room. The smaller one sits on a 4-byte case labeled **FLOAT**. The bigger one is 8 bytes, labeled **DOUBLE**.

**BYTE:** These are called floating-point numbers, because the position of the point floats depending on how big the number is. With the same number of bytes you can weigh both the length of a galaxy and a speck of dust. But the number of digits on the display is fixed.

**DENIZ:** How many digits?

**BYTE:** `float`: 4 bytes, about 6–7 reliable digits. `double`: 8 bytes, about 15–16 digits.

Byte puts 16,777,217 specks of dust on the small scale. The display shows 16,777,216. He adds one more speck; the display doesn't budge.

```c
#include <stdio.h>

int main(void)
{
    float f = 16777217.0f;
    double d = 16777217.0;
    printf("%d\n", f == 16777216.0f);
    printf("%d\n", d == 16777216.0);
    return 0;
}
```

Real output:

```
1
0
```

**DENIZ:** `float` can't tell two eight-digit numbers apart: to it, 16777217 and 16777216 are the same. `double` can.

**BYTE:** Did you notice the `f` at the end of the constants? If you write `98.6`, that's a `double` constant. If you want a `float`, you write `98.6f`. Decimal constants are `double` by default.

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", 98.6f == 98.6);
    return 0;
}
```

Real output: `0`. *(Verified with python: `98.6f` is stored in memory as 98.59999847412109375; `98.6` is a much closer value at `double` precision.)*

**DENIZ:** Even the same number, weighed on two scales, doesn't come out equal.

**BYTE:** That's why you use `double` unless there's a reason not to. Even the jeweler picks the bigger scale.

The jeweler's ledger lies open. A customer bought a ring for 10.50 lira, with a 1.75 lira discount. By the end of the month, the accounts kept in decimal numbers have drifted, cent by cent.

**DENIZ:** Money. Money shouldn't be kept in decimals, should it?

**BYTE:** Keep the amount as an integer number of cents (kuruş, a hundredth of a lira). Integers don't leave crumbs.

```c
#include <stdio.h>

int main(void)
{
    int price_cents = 1050;
    int discount_cents = 175;
    int remaining_cents = price_cents - discount_cents;
    printf("%d\n", remaining_cents);
    return 0;
}
```

Real output: `875`. That is, 8 lira 75 kuruş, exactly.

**DENIZ:** The case of the missing cents is closed. Nobody stole anything; the scale was speaking binary.

**DENIZ:** So: `float` is 4 bytes with about 6–7 digits, `double` is 8 bytes with about 15–16 digits. Decimal constants are `double` by default; a `float` constant is written `98.6f`. Use `double` unless there's a reason not to. Money is kept as an integer number of cents.

> **[PUZZLE · multiple choice]** The jeweler is having a new cash-register program written. How should the price of an item costing 12.99 lira be stored?
> A) `float price = 12.99f;` · B) `double price = 12.99;` · C) `int price_cents = 1299;` · D) `char price = 12.99;`
> **Solution:** C. Floating-point types can't write 12.99 exactly in binary; the crumbs add up and shift the cents. An integer number of cents is exact and precise. B is more precise than `float`, but still not exact.

---

### Scene 5 · THE TYPE BAZAAR · THE ID OFFICE — INT · afternoon (Act 2: A `char` is a number)

A long, official hall. Filing cabinets behind the counters. Every letter has an ID card: the letter on the front, a number on the back. A giant table on the wall: **ASCII**.

At one counter, letters wait in line: `A`, `B`, `a`, `0`, `7`.

**DENIZ:** A on the front of the card, 65 on the back.

**BYTE:** In memory, the front of the card is never stored. Only the back. A `char` is 1 byte, and it's really an integer. It shows up on the screen as a letter because the screen looks that number up in the ASCII table.

**DENIZ:** So a `char` is a box with a number inside. The letter is that number's pair of glasses.

**BYTE** (lamps rippling like a smile)**:** Your glasses curiosity, left over from last episode. Go on, write me an ID card. Make me an A.

> **[PUZZLE · bit]** Bring Byte's lamps to the value of the character `'A'` in memory.
> Start: `00000000` → Target: `'A'` (ASCII)
> **Solution:** `01000001`. `'A'` = 65 = 64 + 1.

Byte's lamps become `01000001`. Byte sees himself in a mirror and, for a moment, looks like he's turned into a letter.

**BYTE:** Now add one to me.

Deniz touches him: `01000010`.

**DENIZ:** 66. Let me check the table... B.

Byte types into the terminal:

```c
#include <stdio.h>

int main(void)
{
    char letter = 'A';
    printf("%c\n", letter + 1);
    printf("%d\n", letter);
    printf("%d\n", 'a');
    printf("%d\n", '0');
    return 0;
}
```

Real output:

```
B
65
97
48
```

**DENIZ:** `%c` prints the number through the letter glasses, `%d` through the number glasses. Same box, two pairs of glasses. Last episode's fight is here too.

At the counter, `7` steps forward. On the back of its ID card: 55.

**DENIZ:** Wait. The card for the digit 7 says 55.

**BYTE:** Because `'7'` is a character and `7` is a number. The `'7'` in single quotes is the character that corresponds to the number 55. They are not the same thing.

**DENIZ:** So if I have the character `'7'` and I want the number 7?

**BYTE:** The digits are lined up in order in ASCII: `'0'` is 48, `'1'` is 49 ... `'7'` is 55. Subtract `'0'` and the digit itself is left.

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", '7' - '0');
    printf("%d\n", '7');
    return 0;
}
```

Real output:

```
7
55
```

**DENIZ:** 55 minus 48: 7. And if I write `"42"` in double quotes, that's not a number either; it's text.

**DENIZ:** So: a `char` is 1 byte and really an integer; the ASCII table says which number is which character: `'A'` = 65, `'a'` = 97, `'0'` = 48. `'A' + 1` = `'B'`; `'7' - '0'` = 7; `'7'` and `7` are different.

> **[PUZZLE · match]** Match the ID cards with their backs.
> `'a'` → 97 · `'0'` → 48 · `'7' - '0'` → 7 · `'A' + 1` → `'B'` (66)
> **Solution:** Digit characters start at 48, capital letters at 65, lowercase letters at 97.

---

### Scene 6 · THE ID OFFICE · THE FILING CABINET — INT · afternoon (Act 2: Single quotes, double quotes, ş)

The back room of the office. Two separate drawers: one labeled **SINGLE QUOTES**, the other **DOUBLE QUOTES**.

In the single-quote drawer, `'A'` sits in a single box. In the double-quote drawer, `"A"` takes up two boxes: `41` in one, `00` in the next.

**DENIZ:** The same A, two boxes. Who's the zero in the second box?

**BYTE:** The terminator. `'\0'`, the character whose value is 0. Double quotes make a string, and at the end of every string stands a silent guard saying "I end here." `"A"` is two bytes: `'A'` and `'\0'`.

Byte pulls out an instrument borrowed from the scale:

```c
#include <stdio.h>

int main(void)
{
    printf("%zu\n", sizeof("A"));
    printf("%zu\n", sizeof("ş"));
    return 0;
}
```

Real output (source file in UTF-8):

```
2
3
```

**DENIZ:** "ş" is three bytes?

**BYTE:** Two of them are the ş itself: `C5 9F` in UTF-8. The third is the terminator again. Non-ASCII letters like the Turkish ş, ç and ğ (or é) aren't in ASCII; today they're usually encoded as 2 bytes in UTF-8.

**DENIZ:** So if I wrote `char c = 'ş';`...

**BYTE:** It won't fit in a single `char`. You'd be trying to put a two-byte item into one box. This season, pick your letters from ASCII; working with text in other alphabets is a later topic.

Deniz takes the cards for her own name out of the drawer: D, e, n, i, z. Each one a single box. Then she thinks of her city's name and smiles: Bodrum is written with single boxes too.

**DENIZ:** So: single quotes are a character, double quotes are a string. `"A"` is two bytes (`'A'` + `'\0'`). Non-ASCII letters such as ş are 2 bytes in UTF-8 and don't fit in a single `char`.

---

### Scene 7 · THE ID OFFICE · THE ESCAPE DOOR — INT · late afternoon (Act 2: The backslash)

The office's side door. A single symbol above it: `\`. Every character that passes through this door changes its disguise.

A `\n` comes out. It looks like two characters: a backslash and an n. But its ID card has a single number: 10.

**DENIZ:** I type two characters, and one character comes out.

**BYTE:** Escape sequences. Characters that can't be printed, or that have a special meaning, are written with `\`. Each one is **a single** character. The `\` tells the compiler, "don't read the next letter literally; look at its special meaning."

A board next to the door:

| Sequence | Meaning | Value |
|---|---|---|
| `\n` | Newline | 10 |
| `\t` | Tab | 9 |
| `\\` | The backslash itself | 92 |
| `\'` | Single quote | 39 |
| `\"` | Double quote (inside a string) | 34 |
| `\0` | Null character; the end of strings | 0 |
| `\r` | Carriage return | 13 |
| `\a` | Alert sound (bell) | 7 |

```c
#include <stdio.h>

int main(void)
{
    printf("%d\n", '\n');
    printf("%d\n", '\t');
    printf("%d\n", '\\');
    printf("%d\n", '\0');
    printf("%zu\n", sizeof("\n"));
    return 0;
}
```

Real output:

```
10
9
92
0
2
```

**DENIZ:** `sizeof("\n")` is 2. One `\n`, plus the terminator. So `\n` really is a single character.

**BYTE:** Now tell me why `\\` is needed.

**DENIZ:** Because if I write a single `\`, the compiler thinks "an escape is starting." If I want the backslash itself, I have to escape it too.

A letter tries to get through the door. It gets stuck. A note arrives from Dilek's translation room: red.

> **[PUZZLE · faulty line]** Byte wanted to print a quotation. Which line is wrong, and why?
> ```c
> #include <stdio.h>
>
> int main(void)
> {
>     printf("Byte said: "Hello"\n");
>     return 0;
> }
> ```
> Dilek's real note:
> ```
> h.c:5:25: error: expected ')' before 'Hello'
>     5 |     printf("Byte said: "Hello"\n");
>       |           ~             ^~~~~
>       |                         )
> ```
> **Solution:** Line 5. The second `"` inside the string ends the string too early; the compiler sees `Hello` outside the string, as a meaningless name. Double quotes inside a string must be written as `\"`: `printf("Byte said: \"Hello\"\n");`

**DENIZ:** So: escape sequences start with `\`, and each one is a single character. `\n` is newline, `\t` is tab, `\\` is the backslash, `\"` is a double quote inside a string, and `\0` is the character whose value is 0, marking the end of strings.

---

### Scene 8 · THE TYPE BAZAAR · THE BAZAAR SCALE — EXT · sunset (Act 3: `sizeof`)

In the middle of the square, a huge weighbridge. It says **SIZEOF** on top. A strange scale: numbers appear on its display without anything stepping onto it.

**DENIZ:** It knows the weight before the load even arrives.

**BYTE:** Because `sizeof` is not a function; it's an **operator**. Its result is calculated before the program runs, during compilation. While Dilek is translating, she already knows the size of the type; she writes the number right there in the blank.

**DENIZ:** Prove it.

Byte brings a box up to the weighbridge. Inside the box is an instruction: "add 100 to the contents before leaving."

```c
#include <stdio.h>

int main(void)
{
    int x = 5;
    size_t size = sizeof(x = x + 100);
    printf("%zu\n", size);
    printf("%d\n", x);
    return 0;
}
```

Real output:

```
4
5
```

**DENIZ:** `x` is still 5. The assignment never happened.

**BYTE:** The weighbridge only looked at the type of the box: `int`, 4 bytes. It didn't run the instruction inside, because it wasn't time to run anything yet. This is a demonstration; in real code, don't put an assignment inside `sizeof`.

**DENIZ:** And we print the result with `%zu`.

**BYTE:** Because the result of `sizeof` is of type `size_t`: last episode's unsigned size type. You print it with `printf` using `%zu`.

A single plate is nailed to one corner of the weighbridge: **`sizeof(char)` = 1. ALWAYS.**

**DENIZ:** Why is `char` always 1, but not the others?

**BYTE:** Because the unit of `sizeof` is the `char` itself. The others depend on the system; remember `long`. If you use `sizeof` instead of memorizing sizes, your code weighs correctly on every machine. That's what portable code means.

**DENIZ:** So: `sizeof` gives the number of bytes in a type or a variable; it's an operator, not a function, and its result is calculated during compilation. Its result is a `size_t`, printed with `%zu`. `sizeof(char)` is always 1; don't memorize sizes, use `sizeof`.

> **[PUZZLE · fill-in]** What goes in the blank to print the result of `sizeof`?
> ```c
> printf("___\n", sizeof(double));
> ```
> **Solution:** `%zu`. The result of `sizeof` is of type `size_t`.

---

### Scene 9 · THE TYPE BAZAAR · THE EMPTY SHOP — INT · dusk (Act 3: `void`)

The last shop in the bazaar. It has a sign, but inside it's completely empty. One word on the sign: **VOID**.

**DENIZ:** There's a shop, but no goods.

**BYTE:** `void` means "no type, empty." You'll run into it in three places.

Byte draws three doors on the wall.

**BYTE:** The first door: functions that don't return a value. A function whose return type is `void` does its work but gives nothing back. Pattern: `void function_name(...)`.

**DENIZ:** And `main` returned an `int`, because it leaves a status code with the Gatekeeper.

**BYTE:** Right. You know the second door from there too: a function that takes no parameters. Every time you write `int main(void)`, the `void` inside the parentheses says "I take nothing from outside."

**DENIZ:** The third door is locked.

**BYTE:** `void *`. A pointer of unspecified type. That door opens in a later topic.

**DENIZ:** So: `void` means "no type / empty": it shows up as the return type of functions that return no value, as `(void)` for functions that take no parameters, and as `void *` for pointers of unspecified type.

They leave the shop. It has gotten dark. For the first time, the light of the Shore Lighthouse falls right on top of the bazaar.

---

### Scene 10 · THE SHORE LIGHTHOUSE — EXT · night (Finale: The secret of the Fog)

Where the season began. A rocky headland with a lighthouse on top. A low wall around the lighthouse; written on the wall: **THE STANDARD ENDS HERE**. Beyond it, the Fog.

Tonight the Fog is closer than ever. It curls, comes right up to the wall, pulls back.

**DENIZ:** For six episodes, every case led here. Now I'm going to ask.

Deniz sits down at the foot of the wall. Byte is on her shoulder.

**DENIZ:** Who is the Fog, Byte? Is it the one kidnapping the programs?

**BYTE** (lamps very slow, `00011000`)**:** The Fog isn't anyone. The Fog is a place. The place where C's rules say nothing at all.

**DENIZ:** Isn't it evil?

**BYTE:** It's not evil, and it's not good. The standard is like a map. The map says "here, this happens." The Fog is where the map is left blank. Something that goes in there sometimes comes out intact, and sometimes doesn't. Sometimes intact today, and not tomorrow.

The Fog leaves something on top of the wall: a crumpled sheet of paper. Deniz opens it. Her own handwriting. The first program she wrote in the pilot, before she was pulled into the screen.

```c
#include <stdio.h>

int main(void)
{
    int score;
    printf("%d\n", score);
    return 0;
}
```

**DENIZ:** This is mine. I ran it twice, and got two different numbers. That's how all of this started.

**BYTE:** Remember Memory Street. The things in the house everyone thought was empty.

**DENIZ** (slowly)**:** `int score;` I declared it but didn't initialize it. Inside a function. The previous tenant's things were left in the box: a garbage value. C didn't clean the box for me. And I read it.

Dilek's note reappears in the lighthouse beam: the note that never showed up on the night of the pilot, because warnings were off, and that Deniz only saw later in the harbor watchman's ledger:

```
score.c: In function 'main':
score.c:6:5: warning: 'score' is used uninitialized [-Wuninitialized]
    6 |     printf("%d\n", score);
      |     ^~~~~~~~~~~~~~~~~~~~~
score.c:5:9: note: 'score' was declared here
    5 |     int score;
      |         ^~~~~
```

**DENIZ:** If `-Wall -Wextra` had been on, Dilek would have told me on day one.

**BYTE:** On this bazaar's machine, that program once printed `32766`. On your machine it printed something else, and the next day something else again. No rule says which number will come out. That is the Fog.

Deniz stands up. She walks to the edge of the Fog. She lines up all the cases side by side and thinks out loud.

**DENIZ:** In the pilot, an uninitialized variable. On Memory Street, a garbage value. In the bazaar, an overflowing balance: signed overflow. They all led to the same place. None of them was a thief. Every one of them was a step into the place where the rules go silent.

**BYTE:** C doesn't protect you. Python warns you about a mistake; C trusts you and does what you say. Whoever knows the rules doesn't go in there.

**DENIZ:** Then I don't need to be afraid of the Fog. I need to know the map.

The Fog, as if it heard, pulls back a step. The lighthouse turns one full circle.

**DENIZ:** So: undefined behavior (UB) isn't an enemy; it's the place where the standard doesn't say what will happen. The program may crash, give a wrong result, or seem to work. Initialize your variables, check for overflow beforehand, turn on warnings: don't go into the Fog.

---

### Scene 11 · THE MAIN GATE — EXT · midnight (Finale: Going home)

The great gate from the season's third episode. The Gatekeeper is in his usual place; in his hand a ledger, and in the ledger an empty line: **STATUS CODE: ___**.

In Deniz's hand, the corrected version of the sheet that came out of the Fog. She writes it again, right there:

```c
#include <stdio.h>

int main(void)
{
    int score = 0;
    printf("%d\n", score);
    printf("Going home.\n");
    return 0;
}
```

Dilek watches from a distance; no note this time. Kazim opens the package, Riza fetches `printf` from the library and links it into place. The Clock, the giant processor, lights all its lights for a moment and runs the program in a single breath.

```
$ gcc -std=c17 -Wall -Wextra going_home.c -o going_home
$ ./going_home
0
Going home.
$ echo $?
0
```

**GATEKEEPER:** `main` has finished. Status code: zero. Success.

The Gatekeeper writes 0 on the empty line in the ledger and stamps it.

**DENIZ:** When I first came to this gate, I asked why zero means success. It still feels a little strange.

**GATEKEEPER:** There is only one way to succeed, and many ways to fail. Zero says "no problem." The other numbers are set aside to explain what the problem was.

The gate opens a crack. Behind it, a white light: Deniz's room, seen from the other side of the screen.

Deniz turns around. Byte climbs down from her shoulder and stays on the threshold, on the Memory Street side.

**DENIZ:** Aren't you coming?

**BYTE** (lamps at `00000001`, then quickly up to `11111111`, then dark again)**:** I'm a byte, Deniz. This is my home. But know this: in every program you write, in every variable, I'm in there somewhere. Eight lamps. When you write `int`, I'm there with my three siblings.

**DENIZ:** In my next program, I'll initialize you. Promise.

**BYTE:** I know. That's why I'm not afraid of the Fog anymore.

Byte lights up one last time: `01000010`. Deniz smiles; she can read it now: 66. B.

**DENIZ:** B. Byte.

Deniz steps through the gate. Light.

---

### Scene 12 · DENIZ'S ROOM — INT · night, 03:13 (Finale: Final shot)

The first shot of the pilot. The same room, the same desk. The time is 03:13: one minute after the pilot's last shot. The terminal is open on the screen; on the last line, `0`.

Deniz is in her chair. She looks at her hands, then at the screen. Her notebook is open; on the last page, in her own handwriting:

> A `char` is an integer. The Fog is a place. Byte = B.

The small status light in the corner of the keyboard blinks once. Deniz pauses for a moment, then smiles again.

A window opens on the screen by itself. A new file. Its name: `season2.c`. Inside, a single line:

```c
// Season 2: operators, conditions, loops
```

The cursor blinks. It waits.

Fade to black.

---

### Remember this

- `int` for integers and `double` for decimal numbers are the default choices; `float` carries 6–7 digits, `double` 15–16.
- Signed overflow is UB; unsigned overflow wraps around.
- Don't compare decimal numbers with `==`: 0.1 can't be written exactly in binary, and `0.1 + 0.2` doesn't come to exactly `0.3`. Keep money as an integer number of cents.
- A `char` is an integer (`'A'` = 65, `'0'` = 48); `'A'` is a character, `"A"` is a two-byte string. Each escape sequence is a single character; `\0` marks the end of strings.
- Don't memorize sizes, use `sizeof`: it's calculated during compilation, its result is a `size_t`, printed with `%zu`. `void` means "empty" and shows up in three places.

### Next time · Season 2 trailer

*Black screen. A cursor. Then a sound, a familiar one: the ticking of eight small lamps.*

*The map of Machine Land unfolds. Beyond the Type Bazaar, where the Fog has pulled back, a new road appears: the Operators' Workshop, where `/` and `%`, the siblings of `+` and `-`, are at work, and where, for the first time, someone asks why 7 divided by 2 gives 3 and not 3.5. Halfway along the road, a fork: a condition on every signpost. And at the very end, a Ferris wheel chasing its own tail: loops. Whoever gets on doesn't get off until the condition runs out.*

*And in the corner of the map, eight lamps blinking inside the Fog: `01000010`.*

**C: The Machine's Language · Season 2 · Coming soon.**
