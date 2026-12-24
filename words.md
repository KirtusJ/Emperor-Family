# Words

The four projects grew side by side. Most of their words agree. These do not, and somebody who comes from one to the other will be led astray.

## One word, two meanings

| Word | In one | In the other | Proposal |
|---|---|---|---|
| **contract** | Emperor, on SP01: the exact result | Canary: memory and interface, and not the result | Canary keeps it. For the exact result Emperor and Splendida mostly say *policy*, *bound* or *claim* already, and could always |
| **accepted** | Emperor, Splendida: it does what was claimed | Canary: it stays inside its contract. Humboldt: it stays in its cell and ends | Say what was accepted: *right for 25*, *safe under its contract* |
| **reason** | Canary: why something holds | Humboldt: why a program was refused or stopped | Canary keeps it, since it is in the file. Humboldt could say *cause* |
| **Emperor machine code** | Emperor: functions as raw bytes for System V or Windows | Humboldt: EH02, which needs Humboldt's gate and cannot be called alone | *EH02 code* for the second |
| **notes** | Humboldt: the text of a program, `.hn` | Canary: `NOTES=1`, the log of the scout | Another name for the variable |
| **limit** | Emperor, Splendida: the bound of a predicate | Canary: how long the scout searches. Humboldt: also a program | *bound* for the first |
| **proof** | Splendida: evidence for a claim | Canary, in `show`: the number of bytes the reasons take | *reasons* in Canary's output |
| **Emperor** | a protocol, one of the four projects | the penguin, and nearly the name of the family | *Emperor* for the project, *the Emperor* for the bird, *the Emperor family* for all four. [The rest of the names](brand/empire.md#names) |

## Two words for one thing

| Thing | Words | Proposal |
|---|---|---|
| The part that decides and has to be right | receiver, checker, recognizer, verifier, analyzer | *checker* for people, *receiver* where the protocol of Emperor is meant |
| The part that searches and may be wrong | producer, generator, scout, compiler, translator | each keeps its own, and says once that nobody has to trust it |
| How finished it is | alpha, first version | *alpha*, with a number |

## The exit status

| | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Emperor `check`, the receiver of CN01 | yes | no | trouble | |
| Emperor `emperor-fold check` | yes | | no | trouble |
| Splendida `splendida` | yes | no, with the counterexample | malformed, or outside the language | wrong use |
| Splendida `splendida-order` | yes | malformed or wrong use | no | no conclusion |
| Humboldt | yes | no, but 2 for a mistake in the text of a program | trouble | |
| Canary | yes | no | trouble | something happened that had been excluded |

A script that asks two of them has to know both by heart. Proposal: **0 yes, 1 no, 2 the question could not be answered.** Whatever else there is to say gets a number from 3 on. Emperor's `check` and Canary do this already, and so does Splendida's first command, which calls wrong use 3.
