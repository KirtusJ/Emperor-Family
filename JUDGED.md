# How it was judged

On 24 December 2026, by its author, with programs that are not part of what is shipped: Emperor's and Splendida's originals in Rust, a second reader of rules in Python, GNU's tools, and the processor itself. They are in [`judges`](judges). Every count below is from the texts as they are here.

A part only gets bytes. It is never told where they come from. So the same functions were asked about good code, about good code with something changed, and about noise.

## The two libraries against the originals

The same cases went to the Rust originals and to `emperor.txt` and `splendida.txt`. The answers were compared byte for byte: yes or no, but also the reason and the place of a refusal, the whole table of an accepted function with all 65,536 steps, the certificate, and the least counterexample.

| Cases | Answers | Different |
|---|---:|---:|
| Thresholds: all 12 spellings at 18 edges, every change of one byte in 48 of them, every length, a million random ones, and requests SP01 with a damaged head | 1,478,636 | 0 |
| EF01: 8 functions of others and 4 random ones, every byte changed to all 255 other values, every shorter length, one byte more, 100,000 with up to four changes | 378,455 | 0 |
| Every rule of EF01 behind every combination of what can be known of the registers, every rule cut short, bodies of every length from 0 to 140, 7 prefixes with all 256 operations | 2 × 96,775 | 0 |
| Random bodies. For each accepted one all 65,536 steps | 5,000 | 0 |
| Tables FT01, right ones and damaged ones | 200,000 | 0 |
| Proofs: a random function with its own table, or with one cell, one state or the numbering changed | 100,000 | 0 |
| Certificates, right ones and damaged ones | 100,000 | 0 |
| The shortest input counted wrong, against a search that carries whole inputs along | 50,000 | 0 |
| All 95 pieces of machine code, 33 tables and 44 certificates in the two repositories, each with each | 11,889 | 0 |

In the second row the originals accepted 15,439, and among the proofs 38,123 were certificates. In all rows together, each of the eleven reasons of Emperor for a refusal and each of the seven of Splendida occurred. The judge prints how often.

The first counterexample for a machine is the one the original gives: the states in the order in which they are found from state 0, and in each the bytes from 0 to 255. The shortest input counted wrong is an addition. The originals do not have it.

What was found on the way, and is repaired:

- `escape E T` counted nothing. In Humboldt `c == a | b` means `c == (a | b)`. The rule reader said so in its table, and a table by somebody else for the same rule was different.
- An endless loop, `eb fe`, got a yes from Canary, because Canary answers *accepted, may never end*. Now that is a no.
- The search for the shortest wrong input stopped the program for a body that is no EF01.
- The command said that an object file is in order, when a damaged object writer had made one that no linker takes. It looks at more now.

## Would these judges notice a mistake?

`judges/faults.py` changes one sign or one number in a library, a few hundred times, and asks the judges again.

| | Changes | No program any more | Noticed | Not noticed |
|---|---:|---:|---:|---:|
| `rules.txt` | 441 | 11 | 384 | 46 |
| `splendida.txt` | 977 | 5 | 865 | 107 |
| `emperor.txt` | 614 | 8 | 577 | 29 |

**This part is unfinished.** The row for `rules.txt` is from the last state. The other two are from complete runs before the last changes: afterwards the judges got more cases, and in `emperor.txt` the record of a rule became one byte shorter. The run that was to repeat them was stopped.

The author read the lists of those not noticed. Most change nothing that can be seen: a buffer one byte longer, another number below 0 for *no*, a byte that is overwritten later. These were real gaps, and cases were added for them: the place at which a threshold is refused, a request with a damaged head, a body of 115 bytes, a rule cut short by the end of the body, a literal 2 taken for a bit, counting into another register, and a digit `a` in a decimal number. One gap in the judge of rules is open: it does not notice a table with a state too many that nothing leads to. Splendida would not say yes to such a table.

## The rule reader

This is the part that no other part can check, because it says what was asked. `judges/rules.py` has a second reader of rules, written from the help text in Python. It also counts directly in random inputs, by what the words mean, without states. 19,792 random rules, 8,229 of them refused by both, 0 different. Later 1,487 rules at the edge of what is one were added ([`edges.txt`](judges/edges.txt), and every byte in every form). With them and 700 random ones: 2,176 rules, 0 different.

## The whole command

`judges/whole.py` makes a random rule, lets the command write the code, changes some of it, and hands it in again.

393 rules with code from the command, and 1,706 changed copies:

| Emperor | Splendida | Canary | |
|---|---|---|---:|
| yes | yes | yes | 393 made, 106 changed |
| yes | no | yes | 587 |
| yes | no | no | 40 |
| not answered | not answered | yes | 315 |
| not answered | not answered | no | 649 |
| not answered | not answered | not answered | 9 |

For 50 more rules the command knew no code.

For each answer it asked: do the original commands `check`, `emperor-fold`, `splendida` and `splendida-fold` say the same, with the same evidence byte for byte? Does the command `canary`, asked alone, say the same? Do `objcopy`, `nm` and `readelf` find exactly these bytes, one name and no relocation? Then everything the original of Emperor accepted ran on the processor: does it give what the rule says, also when the input is cut in two? If Splendida said no: does it really give the wrong number on the input that was named, and is it right on every shorter one (all inputs of up to 2 bytes, sometimes 3)?

No answer was different. The shortest wrong input had one byte 296 times, two 136 times, three 106 times, four 46 times and five twice. Once a changed function counted everything right and only its states were not those of the rule.

## And

- **Functions by others**, read as data: the ten of Foldsmith, the five of Fram and the one of Tern. The tables made from their rules are theirs, byte for byte, and so are the nine certificates there are. `crlf_buggy` and `ridge_buggy` get a no from Splendida, the others a yes from all.
- **The contracts** are the tightest Canary can show, tried on 13 machines and 11 thresholds: with n − 1 bytes to read, with the length in another register, and with a bound that is one off, Canary says no.
- **Damaged programs inside the command.** A system call put into the machine code of each of the nine, at its beginning and in its middle: refused 18 times of 18, before it ran. One bit changed at random, 400 times: 264 times nothing was written, 136 times the file held the right code under the right name. Never another code. This says what the receiver is for. It does not say that a changed program cannot lie.
- **From nothing.** The three repositories as they are committed, and the two lines from the README: the same file, with Humboldt 0.5.0 and with 0.5.1.
- **For Windows**, under Wine: the same words, files and exit status as on Linux for 21 questions.
- **In C**: [`use.c`](judges/use.c) is linked with two functions and counts line ends in pieces of 7 bytes. GCC takes the headers without a warning, and the C++ compiler takes them too.

## What was not judged

- No other person has looked at it. All judges above were written by the author of the parts.
- Windows itself. Only Wine was there.
- The rules of EF01 and of the thresholds were taken from the originals in Rust. If an original is wrong, this is wrong in the same way. The processor would have shown it only for what ran in `whole.py`.
- Canary's part was not judged here, only that the command passes on what Canary says.
- How long the slowest inputs take. The longest rule tried has 256 bytes.
