# For Splendida

Seen at `229b72d`. The commands of its README and of [the page on inequalities](https://github.com/KirtusJ/Splendida/blob/main/docs/order.md) work as printed, its artwork is what its digests say, and its 128 tests pass.

## What it does for Canary now

A reason in Canary is a sum of facts that shows a goal. Splendida's rule for inequalities judges exactly this. Every reason in Canary's library was written as a claim of Splendida's, with its proof:

> μ · goal = Σ λ · fact + rest, with rest above −μ, over whole numbers. So goal + 1 is above 0, and the goal is not negative.

| Library | Reasons | Different | Confirmed | Damaged copies refused | Places no run gets to | Too large |
|---|---:|---:|---:|---:|---:|---:|
| x86-64 | 8,385 | 2,857 | 2,846 | 2,846 | 10 | 1 |
| x86-64-v3 | 10,074 | 3,600 | 3,572 | 3,572 | 27 | 1 |
| ARM64 | 8,012 | 3,057 | 3,041 | 3,041 | 16 | 0 |

This is the library of Canary 0.1.1. Counted once where its three modules share them, that is 7,521 of 7,575 different reasons.

The two programs share no code, and Splendida's rules were written by Codex, not by Claude. It is the first evidence for Canary's core that does not come from its author. It is about the sums, and not about whether they are the right ones to ask for or whether an instruction does what the checker thinks. That was tried too: when [a function that reads outside its memory](https://github.com/KirtusJ/Canary/issues/2) turned out to be accepted, Splendida confirmed all six of its reasons. The sums were right, and the rule for one instruction was wrong. The test is [`tests/splendida.py`](https://github.com/KirtusJ/Canary/blob/claude-2/brand-and-edges/tests/splendida.py) in Canary.

## 1. Claims whose premises exclude each other

53 reasons say: nobody gets here, the facts contradict each other. Splendida wants a point where the premises hold, so that a claim is not empty, and that is right for its users. For a checker of programs, "these premises exclude each other" is an answer of its own. **Done when** there is a form for it, with a sum that comes out below 0 as the proof.

## 2. Find what Canary's scout does not

`splendida-order solve` searches for the same kind of proof. Of the functions Canary was measured with, clang's versions of `merge` and `xor_key` are refused because no reason was found. **Done when** Splendida finds one of them, or it is known that none exists within its limits.

## 3. One command, or a list of them

There are eight commands, and `splendida --help` says nothing and ends with 3. `splendida-order` without an argument shows how it is done. **Done when** each command says in one line what it is for. Two of them number their exit statuses differently, see [the exit status](../words.md#the-exit-status).

## 4. Its relatives

The README leads to Emperor and names neither Humboldt nor Canary. **Done when** somebody who arrives there learns that its rules carry weight elsewhere too.
