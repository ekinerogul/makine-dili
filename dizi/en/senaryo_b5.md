## Episode 5 · Same Bits, Different Eyes

*In the Type Bazaar, the same four bytes turn into two different numbers in two shops, a counter wraps around to zero and a bank balance falls into the Fog; Deniz discovers that the type decides how much room a box gets and how the bits inside it are read.*

**Topics:** Types: introduction · 4.1 Integer types · 4.2 `signed` and `unsigned` · 4.3 Overflow · 4.4 Exact-size types: `<stdint.h>`

---

### Scene 1 · THE TYPE BAZAAR — EXT · sunset (Cold open)

At the end of Memory Street, the ground changes. The numbered boxes don't stop, but awnings have been stretched over them: the bazaar is built on top of the same street. A sign on every shop door, a pair of glasses on every counter. The air smells of copper and ozone.

In the middle of the bazaar, a wooden crate four boxes wide. On top of it, 32 small lamps blink. The owners of two shops stand on either side of the crate, showing their signs to the crowd.

The left shop's sign: **INT**. The value read through its glasses is chalked on a board: `1078530011`.

The right shop's sign: **FLOAT**. On its board: `3.14159274…`

The crowd murmurs. Someone shouts, "The crate belongs to one, the value to the other!"; nobody listens to anybody.

Deniz and Byte come around the corner. Byte's lamps light up with curiosity: `10101010`.

**DENIZ:** Wait a minute. They're both looking at the same crate. How are they reading two different numbers?

**BYTE:** Welcome to the Type Bazaar. The fight here is always the same: same bits, different glasses.

Deniz walks up to the crate and reads the lamps one by one, with Byte counting alongside.

```
01000000 01001001 00001111 11011011
```

**DENIZ:** Thirty-two lamps. Four bytes. Four houses on Memory Street, the space an `int` takes.

**BYTE:** Or a `float`. That's four bytes too.

A bell rings in the distance. Two new notices are pasted onto the bazaar wall. The wind ripples the paper.

> **MISSING:** The odometer shop's counter went from 999999 to 000000 overnight. Nobody came looking, nobody asked.
>
> **MISSING:** At the bank shop, a customer's balance disappeared after a deposit. Last seen: beyond the Shore Lighthouse.

Deniz looks at the second notice. "Beyond the Shore Lighthouse." A word Deniz has known since the pilot: the Fog.

**DENIZ (whispering):** It's back.

**BYTE** (lamps dimming, `00011000`)**:** It's back.

---

### Opening titles

*On a black screen, a single bit lights up and stays lit. Another one beside it, then another; at eight it's a byte, at four bytes it's a crate. Two different pairs of glasses drop onto the crate, and two different numbers appear in their lenses. Title: **C: The Machine's Language** · Episode 5 · **Same Bits, Different Eyes**.*

---

### Scene 2 · ARCHIVE — INT · black and white (Machines were not the same size)

Archive footage: cabinets the size of refrigerators, punched paper tape, panels of lights. The image flickers slightly.

**ARCHIVIST (V.O.):** At the end of the 1960s, at Bell Labs, the first version of UNIX ran on a PDP-7. That machine's memory word was 18 bits.

The image changes: a smaller, tidier panel.

**ARCHIVIST (V.O.):** Then came the PDP-11: a 16-bit machine whose memory was addressed in 8-bit bytes. C matured on this machine, and in the first C compilers `int` was 16 bits.

A map appears, showing different companies' different machines, connected by arrows.

**ARCHIVIST (V.O.):** C was soon carried to other machines. Each machine had its own natural size. When the ANSI C standard was published in 1989, it did not set the exact size of the types, but their **minimum** size: `int` at least 16 bits, `long` at least 32 bits. The `<limits.h>` header, for finding out the limits of the types, was also part of the standard.

The archive footage cuts to a calendar page: 1999.

**ARCHIVIST (V.O.):** Ten years later came the C99 standard. For jobs that need "exactly 32 bits", such as network protocols and file formats, it added the `<stdint.h>` header and exact-size types such as `int32_t`. `long long` also officially entered the language with this standard.

The image turns to color and returns to the bazaar.

**DENIZ:** So the standard says "at least" because, back when C was written, machines were not the same size.

**BYTE:** You can't tell every machine "this is my size." You say "don't go smaller than this." The machine picks the rest.

---

### Scene 3 · THE TYPE BAZAAR · THE OPTICIAN'S SHOP — INT · evening (Act 1: What does a type decide?)

A long, narrow shop. Hundreds of pairs of glasses on the walls; each one has a type name engraved on its arm: `char`, `short`, `int`, `long`, `float`, `double`. On the counter, the four bytes taken from the crate lie on a cloth.

Deniz picks up a pair with `int` on the arm and puts them on. Digits begin to float above the four bytes: `1078530011`.

Deniz takes them off and puts on the pair marked `float`. The digits slide, and a decimal point appears: `3.14159274…`

**DENIZ:** The bits didn't move. The only thing that changed is my glasses.

**BYTE:** A type has two jobs. First: how many bytes will the box take up? Second: how will the 0s and 1s inside be read?

**DENIZ:** The `int` glasses read these 32 bits as a plain binary number. The `float` glasses use... a different map.

**BYTE:** The `float` glasses split the bits into three groups: a sign bit, an exponent that tells how big the number is, and a fraction that holds the digits. You'll see that map next episode, in the floating point's own shop.

Deniz writes a note next to the four bytes:

```
bits:              01000000 01001001 00001111 11011011
through int:       1078530011
through float:     3.14159274...  (very close to π)
```

*(Machine detail, a later topic: these two readings are real; the bit pattern was verified with python. Reading the same bytes through two pairs of glasses in C requires pointers; that door opens later in the course. Also, x86-64 and ARM machines store these four bytes in memory in reverse order, lowest byte first; here the most significant byte is written on the left so it's comfortable to read.)*

**DENIZ:** Then the fight over the crate is pointless. They're both right.

**BYTE:** Each one is right according to their own glasses. The trouble starts when you look at the crate through the wrong glasses and say, "this number is mine."

**DENIZ:** So: the type decides how many bytes the box takes up in memory and how the bits inside are interpreted. The same 4 bytes are an integer as an `int`, and an entirely different decimal number as a `float`.

> **[PUZZLE · multiple choice]** Why did the two shops read two different values from the same four bytes?
> A) Some bits changed while the crate was being moved.
> B) The `float` shop miscounted the bits.
> C) The bits are the same; the type decides how those bits are interpreted.
> D) Because `int` is 4 bytes and `float` is 8 bytes.
> **Solution:** C. The bits didn't move. `int` and `float` are both typically 4 bytes (so D doesn't hold); the difference is which rule the same pattern is read by.

---

### Scene 4 · THE TYPE BAZAAR · THE ROW OF SIZES — EXT · evening (Act 1: How many rooms?)

The bazaar's main street. The shops are lined up by size: first a tiny one-room hut, then a two-room shop, then four rooms, then eight rooms. A brass plate on every shop door.

| Shop | Plate on the door |
|---|---|
| `char` | 1 room · characters, raw bytes |
| `short` | 2 rooms · -32,768 to 32,767 |
| `int` | 4 rooms · about ±2.1 billion · "The default integer" |
| `long` | ??? |
| `long long` | 8 rooms · about ±9.2 × 10¹⁸ |

Deniz stops in front of the `long` shop. Instead of a room count, two separate plates are nailed to it. One reads **WINDOWS: 4 ROOMS**, the other **LINUX / macOS: 8 ROOMS**.

**DENIZ:** Does this shop grow and shrink depending on which city it opens in?

**BYTE:** Exactly. On 64-bit Linux and macOS, `long` is 8 bytes. On 64-bit Windows it stays at 4 bytes. The standard allows both, because its only condition is "at least 32 bits".

**DENIZ:** On my Mac it's 8. But if a friend compiles the same code on Windows, it's 4.

**BYTE:** And if you trust that "`long` holds big numbers" and put 3 billion in it, the box overflows on Windows. That's why the advice is: use `long` with care.

Byte climbs onto a counter and opens a small terminal window. He prints the bazaar's book of measures:

```c
#include <stdio.h>

int main(void)
{
    printf("%zu\n", sizeof(char));
    printf("%zu\n", sizeof(short));
    printf("%zu\n", sizeof(int));
    printf("%zu\n", sizeof(long));
    printf("%zu\n", sizeof(long long));
    return 0;
}
```

Real output on this bazaar's machine (64-bit Linux, gcc 13):

```
1
2
4
8
8
```

**DENIZ:** I've seen `sizeof` before. We're getting on its scale next episode, right?

**BYTE:** Patience. For now, know this: we answer "how many bytes?" with this scale, not from memory.

**DENIZ:** So the "typical" values in the table are the values of today's 64-bit computers.

**BYTE:** Yes. The standard only draws the floor: `char` at least 8 bits, `short` and `int` at least 16 bits, `long` at least 32 bits, `long long` at least 64 bits. Anything above that is the machine's choice.

**DENIZ:** So: the C standard sets the minimum size of the types, not their exact size. The default choice for an integer is `int`; the size of `long` depends on the system.

> **[PUZZLE · match]** Match the shops with their room counts on a typical 64-bit system.
> `char` → 1 byte · `short` → 2 bytes · `int` → 4 bytes · `long long` → 8 bytes · `long` → depends on the system: 4 on Windows, 8 on Linux/macOS
> **Solution:** `long` doesn't match a single number on its own; its correct answer is the "depends on the system" card.

---

### Scene 5 · THE TYPE BAZAAR · THE ODOMETER SHOP — INT · night (Act 2: Below zero)

The shop from the first missing notice. Inside, the dashboard of an old car, and in the middle a six-digit mechanical counter: `000000`. The shop owner sits silently behind the counter, watching it. A sign on the wall: **UNSIGNED · NO NEGATIVE NUMBERS**.

**DENIZ:** Last night it was 999999. It went one more kilometer, and now it's 000000.

**BYTE:** The counter has no seventh digit. When it runs out of room, it wraps back to the start.

**DENIZ:** So is this a bug?

**BYTE:** No. This is the shop's rule. Unsigned types hold only 0 and positive numbers. They add the room that would have gone to negatives to the positive side: a 4-byte `unsigned int` holds from 0 to about 4.29 billion.

**DENIZ:** And if I subtract 1 from 0?

**BYTE:** There's no room called −1. The counter wraps backward: to the largest value.

Byte sets himself down on the counter. His eight lamps line up like a small odometer.

**BYTE:** Think of me as one byte, an `unsigned char`. I have eight lamps and 256 states: 0 to 255. Go on, light me up to my largest value.

> **[PUZZLE · bit]** Bring Byte's lamps to the largest value an `unsigned char` can hold.
> Start: `00000000` → Target: 255
> **Solution:** `11111111`. All eight lamps lit: 128+64+32+16+8+4+2+1 = 255.

When all the lamps are lit, Byte glows, `11111111`. Then Deniz touches him once more with a finger: "+1".

All eight lamps go dark at the same moment: `00000000`.

**BYTE** (voice trembling)**:** There it is. The odometer. I don't have a ninth lamp.

Byte types into the terminal:

```c
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    uint8_t counter = 255;
    counter = counter + 1;
    printf("%d\n", counter);

    unsigned char empty = 0;
    empty = empty - 1;
    printf("%d\n", empty);
    return 0;
}
```

Real output:

```
0
255
```

**DENIZ:** Do both of these come out the same every time?

**BYTE:** Every time, on every machine. With unsigned types, overflow is **defined**: the result wraps around. This shop never goes near the Fog.

**DENIZ:** Then the counter didn't go missing. It followed the rule. The first half of the case is closed.

**DENIZ:** So: an unsigned number can't go below 0; subtract 1 from 0 and it wraps around to the largest value. This behavior is defined.

> **[PUZZLE · output]** What do these lines print?
> ```c
> unsigned char empty = 0;
> empty = empty - 1;
> printf("%d\n", empty);
> ```
> A) -1 · B) 0 · C) 255 · D) Undefined behavior
> **Solution:** C) 255. An `unsigned char` can't hold −1; it wraps backward from 0 and takes the largest value, 255. Not D, because unsigned overflow is defined.

---

### Scene 6 · THE TYPE BAZAAR · THE TWO-FACED INN — INT · night (Act 2: The sign of `char`)

An old stone inn. At the entrance, a mirrored door. Two different words on its two faces: **SIGNED** on the front, **UNSIGNED** on the back. The door keeps turning in the wind.

Deniz looks inside. Which face of the door looks out onto the street depends on which machine's street it stands on.

**DENIZ:** Why does the `char` shop keep turning its door like someone who can't make up their mind?

**BYTE:** Because the standard didn't give it a fixed face. Whether `char` is signed or unsigned depends on the system. `int`, `short` and `long` are signed by default; `char` carries no such guarantee.

Byte types a test into the terminal:

```c
#include <stdio.h>

int main(void)
{
    char c = 200;
    unsigned char u = 200;
    printf("%d\n", c);
    printf("%d\n", u);
    return 0;
}
```

Real output on this machine (x86-64 Linux):

```
-56
200
```

Then Byte compiles the same code with a flag, imitating a machine that treats `char` as unsigned: `gcc -std=c17 -Wall -Wextra -funsigned-char`. Output:

```
200
200
```

**DENIZ:** Same code, same 200. −56 on one machine, 200 on the other. And the compiler didn't say a thing, even with `-Wall -Wextra`.

**BYTE:** On x86-64 machines and on Apple's Macs, `char` is usually signed. On Linux machines with ARM processors, it's usually unsigned. Your code doesn't know which one it's on.

**DENIZ:** Then if I'm working with raw bytes, say a byte read from a file, or the color of a pixel...

**BYTE:** ...you fix the door yourself: you write `unsigned char` explicitly. That way 0–255 stays the same everywhere.

**DENIZ:** So: whether `char` is signed or unsigned depends on the system. When you work with raw bytes, write `unsigned char` explicitly.

---

### Scene 7 · THE TYPE BAZAAR · THE BANK SHOP — INT · midnight (Act 3: The number that fell into the Fog)

The shop from the second notice. A marble counter, and behind it a safe four boxes wide. Engraved on the safe's door: **`int` · SIGNED**. The balance visible through the safe's glass: `2147483647`.

The safe has no back wall. The back opens straight onto a foggy void. Deep inside the Fog, far away, the light of the Shore Lighthouse turns.

**DENIZ:** This safe is full to the brim.

**BYTE:** `INT_MAX`. The largest number a 4-byte `int` can hold: 2,147,483,647.

Deniz reads the slip on the counter: "Deposit: 1." The slip goes into the safe. The digits behind the glass tremble for a moment. Then the Fog fills the safe. The digits blur.

Someone comes in through the door: Dilek. The master translator from the Harbor. A thick ledger in her hand, looking over the top of her glasses.

**DILEK:** Did you call me, or did the Fog?

**DENIZ:** Dilek. You're the compiler. Why does this safe open onto the Fog?

**DILEK:** Because overflow in a signed type is undefined behavior. The standard says not a single word about what happens when you add 1 to `INT_MAX`. Where it says nothing, that's the Fog.

**DENIZ:** But in the counter shop it wrapped around. Here it goes negative, to the smallest number, doesn't it?

**DILEK** (opening the ledger)**:** Don't think "it goes negative." I don't think that way. I think this: the author of this program follows the rules; therefore the overflow will never happen. And I arrange the code accordingly.

Dilek tears a page from the ledger and pastes it into the terminal:

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    int x = INT_MAX;
    int y = x + 1;
    printf("%d\n", y);
    printf("%d\n", y > x);
    printf("%d\n", x + 1 > x);
    return 0;
}
```

*(The comparison operator `>` comes later in the course, in the same family as `==`: it gives `1` if true and `0` if not. It's borrowed here only to show the Fog.)*

With `gcc -std=c17 -Wall -Wextra`, the real output on this machine (both `-O0` and `-O2`):

```
-2147483648
0
1
```

Deniz reads the lines one by one. Byte's lamps blink in a jumble: `01101001`, `10010110`.

**DENIZ:** Hold on. The second line says `y` is not greater than `x`: 0. The third line says `x + 1` is greater than `x`: 1. The same calculation, in the same program, two different answers.

**DILEK:** When I looked at the third line, I didn't calculate anything. I said, "Add 1 to a number and it gets bigger; overflow doesn't happen; so the result is always 1," and I wrote 1 there. On the second line, I had a ready-made `y`; the machine read it.

**DENIZ:** So if I see −2147483648 and think "it wrapped around," I've seen what this machine did this time. Not the rule.

**DILEK:** There is no rule. That's why it's the Fog.

Byte pulls a detector out from the edge of the counter: `-fsanitize=undefined`. The same code is compiled with it. A red line drops onto the screen:

```
of2.c:7:9: runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'
```

**BYTE:** The Fog detector. It says "2147483647 + 1 cannot be represented in type `int`". This tool, which comes with the compiler, watches the program while it runs and catches the moment it steps into undefined behavior. (A later topic, in the toolbox.)

**DILEK:** One more thing. If you write it with constants, I'll warn you too:

```
w.c:6:21: warning: integer overflow in expression of type 'int' results in '-2147483648' [-Woverflow]
    6 |     int z = INT_MAX + 1;
      |                     ^
```

**DILEK:** Don't be fooled by this note saying "results in −2147483648". That's what I do with this constant on this machine. A warning note means "this cargo is suspicious." Take warnings as seriously as errors: a lot of UB starts out as a warning.

**DENIZ:** The missing balance didn't disappear. It walked into a place where it could never exist.

**DENIZ:** So: overflow in signed types is UB. Don't think "it goes negative"; the compiler assumes the overflow will never happen and may change the code accordingly. In unsigned types, overflow is defined: it wraps around.

> **[PUZZLE · output]** What do these lines print?
> ```c
> int x = INT_MAX;
> x = x + 1;
> printf("%d\n", x);
> ```
> A) -2147483648 · B) 0 · C) 2147483648 · D) Undefined behavior: can't be predicted
> **Solution:** D. Signed overflow is UB. Seeing −2147483648 once on this machine is no guarantee that you'll see the same thing on the next compile or on another machine. And C) doesn't fit in an `int` at all.

---

### Scene 8 · THE TYPE BAZAAR · THE CUSTOMS COUNTER — INT · midnight (Act 3: Measure first)

Next to the bank shop, a small customs booth. Kazim has opened a branch here, away from the Harbor. On his counter, rubber stamps; on the parcels, header file labels.

**KAZIM:** A matter of limits? Limits are my department. Here you are, the `<limits.h>` parcel. Inside is the official list of limits.

Kazim opens the parcel and pours the contents onto the counter exactly as they are: cards. Each card has a name and a value.

| Card | Value on this machine |
|---|---|
| `INT_MAX` | 2147483647 |
| `INT_MIN` | -2147483648 |
| `UCHAR_MAX` | 255 |

**KAZIM:** You write `#include <limits.h>`, and I copy these cards into your code. You don't write numbers from memory; whatever limit the machine has, the card tells you.

**DENIZ:** So what should have been done to save the balance?

**BYTE:** There are two ways. First: if the result might not fit, choose a bigger type. If the balance had been in the `long long` safe, it would have had eight rooms.

**DENIZ:** And the second?

**BYTE:** Check **before** the operation. Looking after the overflow is no use; by then you're already in the Fog. Measure first how much free room is left in the safe.

Byte types into the terminal:

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    int balance = 2147483000;
    int deposit = 500;
    printf("%d\n", INT_MAX - balance);
    balance = balance + deposit;
    printf("%d\n", balance);
    return 0;
}
```

Real output:

```
647
2147483500
```

**DENIZ:** `INT_MAX - balance` tells me the free room left in the safe: 647. Because it's a subtraction, it can't overflow itself. A deposit of 500 fits.

**BYTE:** And if you'd wanted to deposit 700, you'd see 647 left and not do the operation. We'll turn the decision "deposit if there's room, otherwise don't" into code in Season 2, when conditions arrive. But that's the idea: measure first, then add.

**DENIZ:** So: to protect against overflow, either use a bigger type or check before the operation. The limits are known by names in `<limits.h>`, such as `INT_MAX` and `INT_MIN`.

---

### Scene 9 · THE TYPE BAZAAR · THE EXACT-SIZE WORKSHOP — INT · night (Act 3: `<stdint.h>`)

The quietest shop in the bazaar. Here, nothing changes size from city to city. Molds on the shelves, labeled `int8_t`, `int16_t`, `int32_t`, `int64_t`; on the next shelf, `uint8_t`, `uint16_t`, `uint32_t`, `uint64_t`. Every mold is precise to the millimeter.

**DENIZ:** This shop's plates don't say "at least."

**BYTE:** Here they say "exactly." `int32_t` is a signed integer of exactly 32 bits, everywhere. `uint8_t` is exactly 8 bits, unsigned. The `u` at the front means unsigned.

**DENIZ:** Why a separate shop? Isn't `int` already 4 bytes?

**BYTE:** Today, on your machine. But remember the archive: once it was 2 bytes, and the standard still says at least 16 bits. If a file format says "this field is 4 bytes," or a packet coming over the network, or the tiny processor inside a washing machine... there's no room for guessing there.

Byte picks up a mold and pours a number into it:

```c
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    int32_t vault = 2000000000;
    printf("%d\n", vault);
    printf("%zu\n", sizeof(vault));
    return 0;
}
```

Real output:

```
2000000000
4
```

At the very end of the shelf stands a separate mold labeled `size_t`. It casts a long shadow.

**DENIZ:** Is this a size type too?

**BYTE:** It's the unsigned type that holds sizes in memory and array indexes. The result of `sizeof` is of this type. Unsigned, because the size of something can't be negative.

**DENIZ:** Was `%zu` for that?

**BYTE:** Exactly. We get on the scale next episode.

**DENIZ:** So: where size matters (file formats, networking, embedded systems), use exact-size types from `<stdint.h>` such as `int32_t` and `uint8_t`. `size_t` is the unsigned type that holds sizes.

> **[PUZZLE · fill-in]** A file format says "this field is a signed integer of exactly 32 bits." `INT_MAX` will be used as well. What goes in the blanks?
> ```c
> #include <stdio.h>
> #include <___>
> #include <stdint.h>
>
> ___ vault = 2000000000;
> printf("%d\n", vault);
> ```
> **Solution:** `limits.h` and `int32_t`. The limits live in `<limits.h>`, the exact-size types in `<stdint.h>`.

---

### Scene 10 · THE TYPE BAZAAR · THE SQUARE — EXT · dawn (Closing)

The crate is still in the square. The two shop owners are tired, but they're not shouting anymore. Deniz puts up two signs in front of the crate: one says **THROUGH INT GLASSES: 1078530011**, the other **THROUGH FLOAT GLASSES: 3.14159274…**. Beneath them, a third sign: **THE BITS: THE SAME**.

**DENIZ:** Two cases, two different endings. The counter followed the rule and wrapped around. The balance walked to where the rules end.

**BYTE:** And where the rules end...

**DENIZ:** ...is always the same place. The program in the pilot that gave two different numbers. The previous tenant's things on Memory Street. And now the overflowing balance. Every case points to the Fog.

In the distance, the light of the Shore Lighthouse turns above the Fog. For a moment, a shape seems to appear inside the Fog, then it's gone.

**BYTE** (lamps slowly, `00111100`)**:** There's one more thing. In the far corner of the bazaar there's a jeweler. Their scale always weighs a speck of dust short. Cents are going missing.

**DENIZ:** A jeweler?

**BYTE:** The floating-point jeweler.

On Deniz's face, the same question carried since the start of the season: *What's underneath this?*

Fade to black.

---

### Remember this

- A type tells you two things: how many bytes the box takes up, and how the bits inside are read. The same 4 bytes are an integer through `int` glasses and an entirely different decimal number through `float` glasses.
- The C standard sets a **minimum** size, not an exact one. The default choice for an integer is `int`. `long` is 4 bytes on Windows and 8 on Linux/macOS; think twice before relying on it.
- `unsigned` types can't go below 0; when they overflow they wrap around like an odometer, and this is **defined**.
- Signed overflow is **UB**. Don't think "it goes negative"; the compiler assumes overflow won't happen. Check beforehand or choose a bigger type; the limits are in `<limits.h>`.
- The sign of `char` depends on the system; for raw bytes, write `unsigned char`. If size matters, `<stdint.h>`: `int32_t`, `uint8_t`. For sizes, the unsigned `size_t`.

### Next time

*On the jeweler's scale, 0.1 and 0.2 sit side by side, and their total won't come to 0.3. At an ID office every letter carries a number; but "ş" can't fit through the door on its own. The bazaar's scale knows how heavy everything is before the program even runs. And at the Shore Lighthouse, the question that has waited since the start of the season finally gets its answer: what is the Fog? Will Deniz be able to go home?* **Season finale: The Floating Point.**
