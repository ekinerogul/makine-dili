## Episode 4 · The Numbered Street

*Logline:* Tracking down `tenant`, a program whose status code changes every night, Deniz arrives on Memory Street, where Byte was born, and finds the previous tenant's belongings in a house everyone assumed was empty.

*Topics:* Variables and memory: introduction (variable = name + type + value + address) · 3.1 How to think about memory · 3.2 Declaration, assignment, initialization · 3.3 Uninitialized variables · 3.4 Naming rules

---

### Scene 1 · MEMORY STREET — EXT · night (Cold open)

A long, perfectly straight street. On both sides, identical tiny houses wall to wall, all the way to the horizon. A brass number on every door: 1998, 1999, 2000, 2001... Eight small windows on every front; some lit, some dark. The street is silent, except for the deep tick-tick of the Clock somewhere far away.

Someone is standing in front of one house: DENIZ. In Deniz's palm, BYTE. This time Byte's eight lamps are not blinking; they all glow at half strength, flickering.

**DENIZ:** This is the address in the Gatekeeper's ledger. The `tenant` program rented a house on this street.

**BYTE:** (whispering) These paving stones... This is where I first lit up. Right on that corner.

A breeze with no wind behind it comes from one end of the street. From under a door, number 2048, a thin, low Fog seeps out. The sign above the door reads: `tenant`.

**DENIZ:** According to the ledger, this program's status code was 0 one night, 112 the next, 64 the night after. Same code, different results. Like in the pilot.

Deniz pushes the door. It creaks. Inside it is dark. But not empty: a half-finished glass of tea on the table, a photo of a stranger on the wall, boxes on the floor.

**DENIZ:** Someone lives here.

**BYTE:** No. Someone **used to** live here.

**[OPENING TITLES]** *Black screen. Eight dots side by side; one is lit. Then two, then four. Numbers stream past in binary: 00000001, 00000010, 00000100... Sounds: a key turning in a lock, footsteps echoing in an empty house. Title: C: THE MACHINE'S LANGUAGE — Episode 4: The Numbered Street.*

---

### Scene 2 · ARCHIVE — INT · black and white (From rings to streets)

Black-and-white footage: thousands of rings smaller than grains of rice, threaded onto a wire mesh. A magnifying glass moves in.

**ARCHIVIST:** A **bit** (binary digit) is the smallest unit of information: it can be 0 or 1. From the 1950s into the 1970s, the main memory of computers was mostly built from rings like these: magnetic core memory. Each tiny ferrite ring held a single bit in the direction of its magnetization.

**ARCHIVIST:** What programmers still call a "core dump" today, the memory dump of a crashed program, takes its name from these cores.

The footage changes: IBM's large machine halls.

**ARCHIVIST:** In 1956, during the design of a computer called Stretch at IBM, Werner Buchholz coined a word for a group of bits handled together: **byte**. The word comes from "bite"; it is spelled with a "y" so that it would not be confused with "bit".

**ARCHIVIST:** In those years, the number of bits in a byte varied from machine to machine. In 1964, IBM's System/360 family used an 8-bit byte. As that family spread, 8 bits became the size of a byte accepted almost everywhere.

---

### Scene 3 · ARCHIVE — INT · black and white (B's words, C's bytes)

Bell Labs. A PDP-7, then a smaller PDP-11 covered in switches.

**ARCHIVIST:** UNIX was first written on a PDP-7. That machine's memory was made of 18-bit **words**. The B language had no types; everything was a machine word.

**ARCHIVIST:** Then came the PDP-11. This machine numbered its memory **byte by byte**: every byte had its own address. B, with no types, struggled to work with characters on a machine like this.

**ARCHIVIST:** In 1971, Dennis Ritchie began adding a character type to B. As types were added, the language changed, and C emerged. In other words, C's types were born, in part, from a machine whose bytes were numbered one by one.

The image turns to color: the brass door numbers of Memory Street, one after another.

---

### Scene 4 · MEMORY STREET — EXT · night (Act 1: Homecoming)

Deniz and Byte step back from `tenant`'s door. Byte slips out of Deniz's palm onto the pavement and rolls toward a side street. Deniz follows. A small house, number 1999. Eight windows on its front. Byte stops and looks.

**BYTE:** This is my home. 1999.

**DENIZ:** It's the same size as you.

**BYTE:** Of course. Every house on this street is one byte. Eight rooms, one lamp in each room. I'm not someone who lives inside a house, Deniz. I am the house.

Byte stands in front of the house; the windows blink in time with Byte's lamps. For a moment both give off the same light: `11111111`.

**DENIZ:** (quietly) Welcome home.

**BYTE:** (lamps slowly at `00111100`, like a smile) Good to be home.

**DENIZ:** So what is this street? What is it really?

**BYTE:** The computer's memory. **RAM**. A long street of numbered boxes lined up side by side. Each box holds 1 byte, which is 8 bits. Each one has an **address**: its door number.

**DENIZ:** 8 lamps. Each one on or off. How many different light patterns does that make?

**BYTE:** One lamp: 2 states. Two lamps: 2 × 2 = 4. Three lamps: 8. Every new lamp doubles the number of states. Eight lamps: 2⁸ = 256. A byte can hold 256 different values.

> **[PUZZLE · bit]** Byte's house has 256 different light patterns: the smallest is 0, all lamps off. Light Byte's lamps so that they show the **largest** value a single byte can hold. (Start: `00000000`.)
> **Solution:** `11111111` = 255. The eight lamps are worth 128, 64, 32, 16, 8, 4, 2, 1; added together they make 255. From 0 to 255 there are 256 values.

**BYTE:** (all lamps lit) This is me at my happiest, at home.

**DENIZ:** So: memory is a street of numbered boxes. Each box is 1 byte, 1 byte is 8 bits, and 8 bits give 256 different values.

---

### Scene 5 · MEMORY STREET — EXT · night (A family with four houses)

Movement further down the street. Four adjoining houses, 2000 to 2003, switch on their lights at the same moment. A single sign is hung across all four doors: `int age`. A moving truck drives off.

**DENIZ:** A family rented four houses at once?

**BYTE:** The `int` family. An `int` usually takes 4 bytes, so it uses 4 boxes side by side.

**DENIZ:** Which door does the mail carrier leave the letter at? There are four.

**BYTE:** Always the first. A variable's address is the number of its first box. This family's address is 2000.

Deniz looks at the sign. The door numbers come into focus.

**BYTE:** A note: real addresses aren't short numbers like 2000; they're much bigger numbers, usually written in hexadecimal. I'm saying 2000 here to keep it readable.

**DENIZ:** So when I say `age`, what does the computer say?

**BYTE:** When you give a variable a name, the compiler pairs that name with an address. You use the name; the computer uses the address. The sign is for you; the number is for the Clock.

The windows light up. Byte squints.

**BYTE:** A detail beyond our topics: if `age` holds 27, then on today's x86-64 and most ARM computers the bytes are laid out starting from the little end (little-endian). 27 lights up in the first house, and the other three stay dark:

```
2000: 00011011   (27)
2001: 00000000
2002: 00000000
2003: 00000000
```

**DENIZ:** So: an `int` usually takes 4 boxes, and its address is the number of the first box.

---

### Scene 6 · MEMORY STREET — EXT · night (A four-part ID)

Deniz stands in front of the `age` family's door. Next to the door, an ID frame: four empty slots.

**BYTE:** Every tenant has a four-part ID. A **variable** is a box in memory that has a name.

> **[PUZZLE · match]** Fill the four slots in the `age` family's ID frame. Match each part with its meaning.
> **name** ↔ `age` (what's written on the sign, what you use) · **type** ↔ `int` (what can go inside and how many boxes it takes) · **value** ↔ `27` (what's inside right now) · **address** ↔ `2000` (the number of the first box)
> **Solution:** Variable = name + type + value + address. The name is for you, the address is for the computer; the type sets the size of the box and what can go inside, and the value is what it holds at that moment.

**DENIZ:** So: a variable has four things: its name, its type, its value and its address in memory.

---

### Scene 7 · MEMORY STREET — INT · night (Act 2: The lease)

A small real-estate office at the top of the street. At the desk, DILEK, with contracts in front of her. She has come over from the translation room on business.

**DILEK:** I read the contracts. The compiler arranges the spots on the street. Three kinds of paperwork come in.

Dilek lays three sheets side by side.

**DILEK:** The first is a **declaration**: `type name;`. It introduces the tenant and reserves a place. The sign goes up, but no furniture goes in.

**DILEK:** The second is an **assignment**: `name = value;`. It puts furniture into an existing tenant's house.

**DILEK:** The third is an **initialization**: `type name = value;`. The tenant arrives with their furniture on moving day. Declaration and first value at the same time.

Deniz writes a program; houses on the street light up one after another.

```c
#include <stdio.h>

int main(void)
{
    int age;
    int level = 3, unit = 12;
    age = 26;
    age = age + 1;
    printf("%d %d %d\n", age, level, unit);
    return 0;
}
```

**DENIZ:** `int level = 3, unit = 12;` Two tenants on one sheet?

**DILEK:** If they're the same type, yes. You separate the variables with commas.

> **[PUZZLE · output]** What does this program print?
> a) `26 3 12` · b) `27 3 12` · c) `27 12 3` · d) It doesn't compile; `age = age + 1` is impossible in math.
> **Solution:** b. `age` was declared first, then assigned 26. `age = age + 1` computes `age + 1` on the right (27) and puts the result into the box on the left. `level` and `unit` were initialized. Real output:
> ```
> 27 3 12
> ```

**DENIZ:** So: a declaration reserves a place, an assignment puts a value into an existing box, and an initialization does both at once.

---

### Scene 8 · MEMORY STREET — EXT · night (The equals sign is an arrow)

Out on the street, Byte is in front of a house called `counter`. Deniz looks confused.

**DENIZ:** `age = age + 1`. If my math teacher saw this... Nothing can be equal to itself plus one.

**BYTE:** Because `=` isn't equality. It's **assignment**. Read it right to left: "Compute the value on the right, put it in the box on the left."

Byte acts it out in a neighboring house: reads the 6 inside (`00000110`), adds one, and puts the result back into the same house: `00000111`.

```c
#include <stdio.h>

int main(void)
{
    int counter = 0;
    counter = counter + 1;
    counter = counter + 1;
    printf("%d\n", counter);
    return 0;
}
```

```
2
```

**BYTE:** You'll see this a lot in C. Updating a variable based on its own old value.

**DENIZ:** And if I want to ask whether two things are equal?

**BYTE:** Two equals signs: `==`. That's a comparison. We'll get to it later in the course; for now, keep the distinction in mind: a single `=` puts, a double `==` asks.

**DENIZ:** So: `=` means "compute the right side, put it on the left." Equality is `==`.

---

### Scene 9 · MEMORY STREET — EXT · night (The five on the wall)

At the end of the street, a huge `5` has been painted on the side wall of a building. A truck has pulled up; in its bed, a box labeled `x`. A mover is trying to stick the box onto the wall.

**DENIZ:** What is he doing?

**BYTE:** It's a contract that says `5 = x;`. "Put the value of x inside 5."

**DILEK:** (from the door of the real-estate office) I rejected that contract.

```c
int main(void)
{
    int x;
    5 = x;
    return 0;
}
```

```
lv.c: In function 'main':
lv.c:4:7: error: lvalue required as left operand of assignment
    4 |     5 = x;
      |       ^
```

> **[PUZZLE · multiple choice]** Why did Dilek reject the `5 = x;` contract?
> a) `=` means equality; 5 and x are not equal. · b) The left side of an assignment must be a box (a writable place); `5` is not a box, it's a value. · c) `x` wasn't initialized; that's the problem. · d) Numbers always go on the right side; it's a spelling rule.
> **Solution:** b. In an assignment, the left side must be a writable place, a box. This is called an **lvalue**. `5` has no address; nothing can be put inside it. (If Deniz picks a, Byte says: "That's the math habit of `=`; but in C, `=` means put.")

**DENIZ:** So: the left side of an assignment has to be a box, an lvalue. A number painted on a wall isn't a house.

The mover puts the box down and goes back to the truck.

---

### Scene 10 · MEMORY STREET — INT · night (Act 3: The previous tenant)

Number 2048. `tenant`'s house. Deniz and Byte are inside. Half a glass of tea on the table, a stranger's photo on the wall, boxes on the floor. The light in the windows is random: `01110000`.

**DENIZ:** Whose things are these?

**BYTE:** Whoever lived here before. Another function, another variable. Its work was done, it left. It left its things behind.

Deniz looks at the contract hanging by the door: the code of the `tenant` program.

```c
int main(void)
{
    int tenant;
    return tenant;
}
```

**DENIZ:** `int tenant;` There's a declaration. No assignment. No initialization.

**BYTE:** The sign went up, but nobody put anything inside. And C doesn't clean the box for you.

**DENIZ:** Then it should hold 0. An empty house.

**BYTE:** There are no empty houses, Deniz. On this street, every lamp is in some state. On or off. What you think is "empty" is the light left over from the previous tenant. That's called a **garbage value**.

> **[PUZZLE · multiple choice]** When this program finishes, which status code ends up in the Gatekeeper's ledger, that is, in the output of `echo $?`?
> a) `0`, because C automatically sets every variable to 0. · b) It can't be predicted: reading an uninitialized variable is a mistake and can lead to undefined behavior (UB). · c) None; the program doesn't compile. · d) The same number on every run; we don't know in advance which one.
> **Solution:** b. A variable declared inside a function and never given a value holds whatever was left in that box before. Reading that value is a mistake, and in some cases it is UB: the program may give the right result one day and the wrong one the next. (If Deniz picks c, Byte says: "It compiles; but Dilek warns you. Hearing a warning isn't enough; you have to listen to it.")

The Fog under the door takes a step into the room. The photo on the table fades, and a different photo takes its place.

**DENIZ:** The Gatekeeper's ledger. 0, 112, 64. The program hands the gate whatever it finds inside `tenant`. That's why the number is different every night.

**BYTE:** Or the same house's furniture from a different night. And the standard says nothing about what this will do. That is the Fog.

**DILEK:** (appearing in the doorway, a note in her hand) I did warn you.

```
tenant.c: In function 'main':
tenant.c:4:12: warning: 'tenant' is used uninitialized [-Wuninitialized]
    4 |     return tenant;
      |            ^~~~~~
tenant.c:3:9: note: 'tenant' was declared here
    3 |     int tenant;
      |         ^~~~~~
```

**DENIZ:** If I had compiled without `-Wall -Wextra`, this note would never have come.

**DILEK:** It wouldn't. I checked: without the flags, I don't say a word.

**DENIZ:** So: if I don't initialize a variable inside a function, the previous tenant's things stay inside it, a garbage value. Reading it can lead to UB.

---

### Scene 11 · MEMORY STREET — INT · night (Case closed)

Deniz puts the contract on the table, picks up a pen and makes a single change.

```c
int main(void)
{
    int tenant = 0;
    return tenant;
}
```

The house lights up all at once. The boxes, the photo, the half glass of tea evaporate. The windows: `00000000`. The Fog pulls back under the door; quietly, stubbornly.

```
$ ./tenant
$ echo $?
0
```

**BYTE:** The rule: always initialize a variable before its first use. The safest way is to give it a value when you declare it.

**DENIZ:** Is the Fog gone?

**BYTE:** No. The Fog never goes away. But it can't get into this house anymore.

**DENIZ:** So: if I initialize a variable on the line where I declare it, I choose what goes inside, not the previous tenant.

---

### Scene 12 · MEMORY STREET — EXT · night (Council houses)

At the very top of the street, a row of houses set apart from the others. Their windows are spotless, all dark: `00000000`. Their signs read `street_counter` and `doorbell`.

**DENIZ:** Why are these so clean?

**BYTE:** Council houses. **Global** variables, declared outside of functions, and `static` variables automatically start at 0. They're cleaned when the program starts and handed over that way.

```c
#include <stdio.h>

int street_counter;

int main(void)
{
    static int doorbell;
    printf("%d\n", street_counter);
    printf("%d\n", doorbell);
    return 0;
}
```

```
0
0
```

**DENIZ:** Then what if I make everything global?

**BYTE:** (lamps at `00011000`, like a raised eyebrow) That has a price; it's a later topic. For now, know the exception: an ordinary variable inside a function starts with a garbage value; global and `static` ones start at 0.

**DENIZ:** So: global and `static` variables start at 0. The ones inside a function don't.

---

### Scene 13 · MEMORY STREET — INT · before dawn (The sign maker)

Behind the real-estate office, a sign maker's workshop. On Dilek's table, sign drafts, each one a variable name. Dilek stamps some of them with a red seal.

**DILEK:** The rules for signs are strict. If a sign breaks them, I don't compile.

**DILEK:** You may use letters (`a-z`, `A-Z`), digits (`0-9`) and the underscore (`_`). A name starts with a letter or an underscore; it cannot start with a digit. Keywords such as `int`, `return`, `if`, `while` cannot be names.

Dilek holds up a sign: `int return = 5;`

```
name3.c: In function 'main':
name3.c:3:9: error: expected identifier or '(' before 'return'
    3 |     int return = 5;
      |         ^~~~~~
```

Another sign: `int memory-street = 5;`

```
name2.c: In function 'main':
name2.c:3:15: error: expected '=', ',', ';', 'asm' or '__attribute__' before '-' token
    3 |     int memory-street = 5;
      |               ^
```

**DILEK:** I read a hyphen as a minus sign. Don't use spaces either. And don't use non-ASCII letters such as `ç`, `ş`, `ı` or `é`. Some newer compilers accept them, but they're not portable. On another machine, your sign might not be readable.

> **[PUZZLE · faulty line]** In this list of signs, which line made Dilek stop compiling, and why?
> ```c
> int main(void)
> {
>     int student_count = 30;
>     int _counter = 0;
>     int 2street = 5;
>     int level3 = 3;
>     return 0;
> }
> ```
> **Solution:** Line 5. A name cannot start with a digit; `2street` is read like a number. The real error: `error: invalid suffix "street" on integer constant`. `level3` is valid: a digit can be inside a name, but not at the start. `_counter` compiles too (an underscore followed by a lowercase letter).

---

### Scene 14 · MEMORY STREET — INT · morning (Royal signs)

In a corner of the workshop, two gilded signs: `_Value` and `__tenant`. Dilek doesn't stamp them, but she doesn't touch them either.

**DENIZ:** Don't these compile?

**DILEK:** They compile.

```c
#include <stdio.h>

int main(void)
{
    int _Value = 5;
    int __tenant = 6;
    printf("%d %d\n", _Value, __tenant);
    return 0;
}
```

```
5 6
```

**DENIZ:** Then what's the problem?

**BYTE:** Names that start with an underscore followed by a capital letter (`_Value`) or with two underscores (`__value`) are **reserved** for the compiler and the standard library. Royal signs. The spot may be free today; but if the library uses the same name tomorrow, two tenants will claim the same sign.

**DENIZ:** Like the two `main`s yesterday.

**BYTE:** A similar fight. Also, don't give your own variables the names of standard functions, especially common ones like `printf` or `max`.

**DENIZ:** So: a name that breaks the rules doesn't compile. Names starting with `_Capital` or `__` do compile, but they're reserved; stay away from them.

---

### Scene 15 · MEMORY STREET — EXT · morning (A good sign)

The sun is rising. The street's signs are tidy: `student_count`, `floor_count`, `age`. On one corner, a house with an all-caps sign: `FLOOR_COUNT`.

**BYTE:** There are good habits too. Choose a name that tells the purpose: instead of `x`, `student_count` or `studentCount`.

**DENIZ:** Which one?

**BYTE:** Pick one per project and stick with it. `snake_case`, with underscores, is more common in the C world; `camelCase`, with capitals in the middle, exists too. By tradition, constants and `#define` names are written in `UPPER_CASE`. That's how Kazim likes his `#define` labels.

**DENIZ:** What about short names like `i`, `j`, `n`?

**BYTE:** They're accepted for short loop counters. We'll get to loops in Season 2.

**DENIZ:** So: a name should say what's in the box. Pick a style and don't switch. Constants in capitals.

---

### Scene 16 · MEMORY STREET — EXT · morning (Stay or go?)

In front of Byte's house, 1999. Deniz is sitting on the curb. Byte is on the doorstep.

**DENIZ:** You're home. Do you want to stay?

**BYTE:** (a long silence; the lamps light up one by one, then go dark) Every byte belongs somewhere, Deniz. It has an address. But it's not the address that decides who you are. It's the value inside.

**BYTE:** And my value is on the road I walk with you. (lamps at `11111111`) I'm coming.

Deniz smiles and holds out an open palm. Byte jumps in.

In the distance, where the street ends, the gate of a bazaar. Its sign is colorful: THE TYPE BAZAAR. The shop windows show the same bit patterns, but a different pair of glasses hangs in each shop's window. One shop's counter rolls back to 0. At another shop's door, a number crosses a limit and falls into the Fog.

**DENIZ:** The same lamps. Read differently.

**BYTE:** Because the type decides how the bits are read. That's the bazaar's business.

---

### Remember this

- Variable = name + type + value + address. Memory is a street of numbered boxes; each box is 1 byte, which is 8 bits; 1 byte holds 2⁸ = 256 different values. An `int` usually takes 4 boxes; its address is the number of the first box.
- A declaration reserves a place (`type name;`), an assignment puts in a value (`name = value;`), and an initialization does both at once (`type name = value;`).
- `=` is assignment ("compute the right side, put it on the left"); `==` is comparison. The left side of an assignment must be a box (an lvalue); you cannot write `5 = x`.
- If you don't initialize a variable inside a function, it holds a garbage value; reading it can lead to UB. Global and `static` variables start at 0.
- Names start with a letter or `_`; stay away from names starting with `_Capital` or `__`. Choose names that tell the purpose and stick to one style; constants in `UPPER_CASE`.

### Next time

*The Type Bazaar. The same four bytes are an integer in one shop and something else entirely in the next. A shop's odometer counts backward from 0 and wraps around to the largest number. In another, a number falls into the Fog one step past the limit.* "Numbers overflow here, Deniz. And some of them don't come back."

**Episode 5 · Same Bits, Different Eyes**
