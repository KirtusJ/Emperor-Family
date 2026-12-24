# From a rule to an object file, past all four

You give a rule. You get machine code that does what the rule says, as an object file, and four answers about it. One command does it, and it is one file. No compiler, assembler, Rust, Python or shell takes part.

```
@MAKE@
```

This took @TIME@ on a slow machine. A linker takes `budget.o` as it is.

The same for code from somebody else. This function is from outside. It stays in its memory and it miscounts:

```
@CHECK@
```

## What each of the four answers

These are four questions, not four opinions on one.

| | Question | It is told | A yes means |
|---|---|---|---|
| **Emperor** | What do these bytes compute? | the bytes, nothing else | they are, byte for byte, one of the forms it knows, and this is what that form does |
| **Splendida** | Is that what the rule says? | the bytes and the rule | the result is right for every number, or for every byte in every state. A no comes with the least counterexample |
| **Canary** | Does it touch only what its contract names, keep the contract, and end? | the bytes and a contract | it reads the n bytes it was given and nothing else, writes nothing, and always comes back |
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

It needs [Humboldt](https://github.com/KirtusJ/Humboldt) 0.5 and the texts of [Canary](https://github.com/KirtusJ/Canary), branch `foundation`, commit `@CANARY@`. All three stand in one folder.

```
humboldt run Family/tools/build.txt =Family =Canary --read . --allow programs --allow log --output archive
humboldt run Humboldt/src/build.hb archive --read Humboldt/src --allow programs --output family --executable
```

The result has 1.5 MB. 5 KB of it is Humboldt's gate, the rest is made from texts. `family texts` lists the SHA-256 of each one it was made from.

| | |
|---|---|
| [`emperor.txt`](tools/emperor.txt) | library: which function are these bytes? |
| [`splendida.txt`](tools/splendida.txt) | library: do they do what was asked? Proofs, certificates SF01, replies SP01, least counterexamples |
| [`rules.txt`](tools/rules.txt) | library: what a rule means |
| [`told.txt`](tools/told.txt) | library: tables and bytes in words |
| `rule` `maker` `what` `right` | the programs that use them, each in memory of its own and without any power |
| [`family.txt`](tools/family.txt) | the command. It hands the same bytes to all and compares them with those in the object file |

Canary's part is Canary's own: `rows`, `scout`, `check`, `show` and `object`, taken from its folder and not changed.

## What it cannot do

- **It is an alpha, and one day old.** [How it was judged](JUDGED.md).
- **Two forms of function only.** Thresholds of 32 bits, and EF01: machines with one byte of state that count. For all other code Emperor and Splendida give no answer. Canary still does.
- **System V only.** Functions for callers of Windows are recognized and not judged further. The object file is ELF.
- **Code cannot be written for every rule.** It knows how to for all rules above, except texts of four bytes and more that are not like `ABAB`. For tables it cannot at all. `family check` takes code for them from elsewhere.
- **Canary's yes does not bound the count.** That the upper 24 bits of the result are 0 follows from Emperor's answer. Canary cannot show it for most of these functions.
- **What has to be right:** `rules.txt`, and for a yes `emperor.txt`, `splendida.txt` and Canary's checker; for all of them Humboldt's compiler, translator, receiver and gate; and the command, which Humboldt's gate starts without asking the receiver. The maker and Canary's scout may be wrong.
- **Emperor's and Splendida's parts read EF01 separately**, but one author wrote both on one day. A wrong idea of an instruction could be in both. Canary has its own list of instructions, and it was tried on a processor.
- A yes is about the bytes and a caller who keeps the contract: a readable range of n bytes, and a state that the function itself gave back, or 0.
- It was built and run on Linux only. A Windows file can be built and was not tried.
