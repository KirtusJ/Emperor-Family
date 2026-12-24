# From a rule to an object file, past all four

You give a rule. You get machine code that does what the rule says, as an object file, and four answers about it. One command does it, and it is one file. No compiler, assembler, Rust, Python or shell takes part.

```
$ ./family make 'x: u32 <= 7812500' --name budget -o budget.o
rule       x: u32 <= 7812500
           1 for x from 0 to 7812500, 0 for x from 7812501 on
code       11 bytes: 81 ff 95 35 77 00 19 c0 f7 d8 c3

Emperor    What do these bytes compute?
           1 for x from 0 to 7812500, 0 for x from 7812501 on. x is a number of 32 bits without a sign, in edi
Splendida  Is that what the rule says?
           yes, for every x
Canary     Does it touch only what its contract names, keep that contract, and end?
           yes: fn budget(x: u32) -> u32
             gives result <= 1, x + 7812501*result >= 7812501, x + 4287154795*result <= 4294967295
             # 11 bytes, always ends
Humboldt   Did the programs behind these answers stay in their own memory, and end?
           yes, all 8. Its receiver looked at the machine code of each before it ran

All four say yes. budget.o holds these 11 bytes as budget, and nothing a linker has to fill in.
```

This took 0.03 seconds, and the next one 0.15 to 0.3, on two processor cores that others were using too. A linker takes `budget.o` as it is.

The same for code from somebody else. This function is from outside. It stays in its memory and it miscounts:

```
$ ./family check "pair '~' '#'" ridge_buggy.bin
rule       pair '~' '#'
           state 0: 7e '~' -> 1, else -> 0
           state 1: 23 '#' counted -> 0, 7e '~' -> 1, else -> 0
code       80 bytes: 48 89 f9 44 0f b6 d2 89 f2 31 c0 45 31 c9 41 39 d1 73 35 46 0f b6 04 09 45 89 c3 ...

Emperor    What do these bytes compute?
           a machine with 2 states that reads n bytes and counts
             state 0: 7e '~' -> 1, else -> 0
             state 1: 23 '#' counted -> 0, else -> 0
             the states are stored as 00 01
Splendida  Is that what the rule says?
           no. In state 1, byte 7e '~' has to lead to the state stored as 01, and it leads to the state stored as 00
             The shortest input it counts wrong: 7e 7e 23. It gives 0 and the rule says 1
Canary     Does it touch only what its contract names, keep that contract, and end?
           yes: fn rule(p: read u8[n], n: u32, s: u8) -> u64
             # 80 bytes, always ends
Humboldt   Did the programs behind these answers stay in their own memory, and end?
           yes, all 7. Its receiver looked at the machine code of each before it ran

No: Splendida.
```

## What each of the four answers

These are four questions, not four opinions on one.

| | Question | It is told | A yes means |
|---|---|---|---|
| **Emperor** | What do these bytes compute? | the bytes, nothing else | they are, byte for byte, one of the forms it knows, and this is what that form does |
| **Splendida** | Is that what the rule says? | the bytes and the rule | the result is right for every number, or for every byte in every state. A no comes with the least counterexample |
| **Canary** | Does it touch only what its contract names, keep the contract, and end? | the bytes and a contract | it reads only the n bytes it was given, writes nothing, and always comes back |
| **Humboldt** | Did the programs behind these answers stay in their own memory, and end? | their machine code | each was looked at by Humboldt's receiver before it ran, and each finished |

Humboldt also writes the code. Nobody has to trust that part. If it is wrong, the others say so.

For a threshold, the contract for Canary holds the rule itself. So Canary then shows the result a second time, in its own way, and a wrong bound gets a no from two. For the machines that count, its contract is about memory only.

Exit status: 0 all said yes, 1 one said no, 2 something could not be answered. Files are written only if all four say yes.

## Rules

| | |
|---|---|
| `x: u32 <= 7812500`, or `<` | 1 if it holds, else 0 |
| `byte A` `range A B` `mask M V` `mask! M V` | counts single bytes |
| `pair A B` `triple A B C` `abab A B` `text "GET "` | counts places where these bytes follow each other. They may overlap |
| `edge A B` | counts where a run of bytes from A to B begins, for example a word |
| `span A B` | counts each B that closes an A |
| `escape E T` | counts each T that has no E before it that counts itself |
| `--rule FILE` | a rule from a file, or a table FT01 of up to 256 states |

A byte is `13`, `0x0d` or `'\r'`. Before the four are asked, the command shows what it understood, as numbers or as a table of states. Read that. It is the one step no other part can check.

`family help` lists the rest: a header for C, the plain bytes, Canary's module, Splendida's certificate.

## Build it

It needs [Humboldt](https://github.com/KirtusJ/Humboldt), version 0.5.0 or 0.5.1, and the texts of [Canary](https://github.com/KirtusJ/Canary) at commit `33f10b3` of the branch `compiled`. The three repositories stand in one folder, as `Humboldt`, `Canary` and `Family`.

```
humboldt run Family/tools/build.txt =Family =Canary --read . --allow programs --allow log --output archive
humboldt run Humboldt/src/build.hb archive --read Humboldt/src --allow programs --output family --executable
```

Both versions of Humboldt give the same file, byte for byte. It has 1.5 MB. 5 KB of it is Humboldt's gate, the rest is made from texts. `family texts` lists the SHA-256 of each one. With `=windows` behind `archive`, the second line makes a file for Windows.

| | |
|---|---|
| [`emperor.txt`](tools/emperor.txt) | library: which function are these bytes? |
| [`splendida.txt`](tools/splendida.txt) | library: do they do what was asked? Proofs, certificates SF01, replies SP01, least counterexamples |
| [`rules.txt`](tools/rules.txt) | library: what a rule means |
| [`told.txt`](tools/told.txt) | library: tables and bytes in words |
| `rule` `maker` `what` `right` | the programs that use them, each in memory of its own and without any power |
| [`family.txt`](tools/family.txt) | the command. It hands the same bytes to all and compares them with those in the object file |

Canary's part is Canary's own: `rows`, `scout`, `check`, `show` and `object`, taken from its folder and not changed.

## Unfinished

Work stopped on 24 December 2026 in the middle of judging. The command and all its texts are complete, and every judge but one ran on this state. `judges/faults.py`, which asks whether the judges would notice a mistake, was not repeated for `emperor.txt` and `splendida.txt` after the last changes. Nobody but the author has looked at any of it.

## What it cannot do

- **It is an alpha, and one day old.** [How it was judged](JUDGED.md).
- **Two forms of function only.** Thresholds of 32 bits, and EF01: machines with one byte of state that count. For all other code Emperor and Splendida give no answer. Canary still does.
- **System V only.** Functions for callers of Windows are recognized and not judged further. The object file is ELF.
- **Code cannot be written for every rule.** It knows how to for all rules above, except texts of four bytes and more that are not like `ABAB`. For tables it cannot at all. `family check` takes code for them from elsewhere.
- **Canary's yes does not bound the count.** That the upper 24 bits of the result are 0 follows from what Emperor and Splendida say. Canary can show it for only a few of these functions, so its contract does not mention it.
- **What has to be right:** `rules.txt`; for a yes also `emperor.txt`, `splendida.txt`, and Canary's checker and object writer; for all of them Humboldt's compiler, translator, receiver and gate; and the command, which Humboldt's gate starts without asking the receiver. The maker and Canary's scout may be wrong.
- **Emperor's and Splendida's parts read EF01 separately**, but one author wrote both on one day. A wrong idea of an instruction could be in both. Canary has its own list of instructions, and it was tried on a processor.
- A yes is about the bytes and a caller who keeps the contract: a readable range of n bytes, and a state that the function itself gave back, or 0.
- The file for Windows ran under Wine only. It said the same as the one for Linux on 21 questions.
- Canary's commit is young and its own review is still going on.
