# For Humboldt

Seen in version 0.4, commit `e28bd6b`, on x86-64 Linux. All commands of its README work as printed, both builds give the same bytes, and lines of 5 MB, lists a million deep and texts without an end of line did no harm.

## 1. `serve` writes garbage after one line has failed

```sh
echo 'fn main(a) { put(decimal(100 / number(a)), "\n") return 0 }' > d.txt
humboldt make d.txt
printf '5\n0\n4\n' | humboldt serve d.hb
```

The answer should be 20, a message, and 25. It is 20 and then about forty bytes of zeros and rubbish. With `--keep`, a running total loses what it kept. From the text, `serve d.txt`, it is right.

**Why.** To name the line that failed, the command runs the compiler, in the same cell the program stood in. After that `serve` believes that its own code is still there.

**A repair** is in [`humboldt-serve.patch`](humboldt-serve.patch): after a failure the code is brought back into the cell. With it the answer is right, the command builds itself again to the same bytes, and all 2,172 uses of `tests/command.py` are as expected, on Linux. Windows was not tried. The patch holds the text only:

```sh
git apply humboldt-serve.patch
./humboldt make src/humboldt.hn src/humboldt.hb
```

**Done when** the three lines above give `20` and `25`, and a test does this with `.hb` and with `--keep`.

## 2. `serve` does not show answers

`printf 'a b\nc\n' | humboldt serve programs/words.hb` prints nothing, with status 0. `humboldt run` prints 2 for the first line. The help says that a program without `put` shows its answer. **Done when** both do the same, or the help says that they do not.

## 3. What is too much or missing passes in silence

A third input for `fn main(a, b)` is not mentioned. A program whose `main` is misspelled `mian` runs its first function instead, with status 0. **Done when** both are refused. A missing input is noticed, with the words "a value of the wrong kind"; "input 2 is missing" would lead to the repair.

## 4. A mistake in a program has the status of a missing file

A syntax error ends with 2, "a mistake outside the program" by the help. **Done when** a script can tell the two apart, see [the exit status](../words.md#the-exit-status).

## 5. Fast functions without a host in C

A Humboldt program can use Canary's functions only if a program in C gives them to it, or with `--allow commands`, which allows everything. **Done when** something like `humboldt run rule.hn data --with sort.canary` runs a checked function as a power, and nothing else is allowed by it. This would join the two languages where each is weak: Humboldt decides well and counts slowly, Canary the other way round.
