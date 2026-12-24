# For Humboldt

**Version 0.5 has 1 and 6 done**, looked at on 24 December 2026 with commit `3db856a`: `serve` goes on after a failure, and two functions with one name are refused, with both places. The others are as they were.

Seen in version 0.4, commit `e28bd6b`, on x86-64 Linux. All commands of its README work as printed, both builds give the same bytes, and lines of 5 MB, lists a million deep and texts without an end of line did no harm.

## 1. `serve` writes garbage after one line has failed

```sh
echo 'fn main(a) { put(decimal(100 / number(a)), "\n") return 0 }' > d.txt
humboldt make d.txt
printf '5\n0\n4\n' | humboldt serve d.hb
```

The answer should be 20, a message, and 25. It is 20 and then about forty bytes of zeros and rubbish. With `--keep`, a running total loses what it kept. From the text, `serve d.txt`, it is right.

**Why.** To name the line that failed, the command runs the compiler, in the same cell the program stood in. After that `serve` believes that its own code is still there.

**Repaired** in version 0.5: after a failure the code is brought back into the cell. The mistake was seen on Windows too, in the same form, by the people who built [Tern](plumbing.md).

## 2. `serve` does not show answers

`printf 'a b\nc\n' | humboldt serve programs/words.hb` prints nothing, with status 0. `humboldt run` prints 2 for the first line. The help says that a program without `put` shows its answer. **Done when** both do the same, or the help says that they do not.

## 3. What is too much or missing passes in silence

A third input for `fn main(a, b)` is not mentioned. A program whose `main` is misspelled `mian` runs its first function instead, with status 0. **Done when** both are refused. A missing input is noticed, with the words "a value of the wrong kind"; "input 2 is missing" would lead to the repair.

## 4. A mistake in a program has the status of a missing file

A syntax error ends with 2, "a mistake outside the program" by the help. **Done when** a script can tell the two apart, see [the exit status](../words.md#the-exit-status).

## 5. Fast functions without a host in C

A Humboldt program can use Canary's functions only if a program in C gives them to it, or with `--allow commands`, which allows everything. **Done when** something like `humboldt run rule.hn data --with sort.canary` runs a checked function as a power, and nothing else is allowed by it. This would join the two languages where each is weak: Humboldt decides well and counts slowly, Canary the other way round.

## 6. A program silently replaces a function of a library

`lib1.txt` has `fn helper(x) { return x + 1 }` and `fn lib_f(x) { return helper(x) * 10 }`. A program that says `use lib1`, calls `lib_f(1)` and happens to have a function `helper` of its own that returns 1000 gets 10000 and not 20. Nothing is said. Constants and data behave the same. The way round it is to begin every name of a library with its own name, as [`png.txt`](../brand/png.txt) does. **Done when** a library calls its own functions, or the second one with the same name is refused.

## 7. Refusals that do not lead to the repair

| | It says | It could say |
|---|---|---|
| `read` without `--read` | refused at offset 4: a power that is not allowed read | this program reads files and needs `--read FOLDER` |
| `fn main(a) { read(a) }` without an input | a power said no | input 1 is missing |
| `return a <= 1 == 1` | nothing reaches this statement, at = | comparisons cannot stand behind one another |

**Done when** each names what to change.

## 8. Small things from writing 1,400 lines

Written down after [`check`](../brand/check.hn), [`portrait`](../brand/portrait.hn) and [`png`](../brand/png.txt) here. The limit of 16 values was never in the way, and a mistake inside a library is reported with its file and line. Missing were: a signed read of two bytes, a way to join texts, and names for the places in a list that number themselves. The one mistake that took long to find was two constants with the same number for one list.
