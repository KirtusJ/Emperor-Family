# For Emperor

Seen at `2734ae2`, with the branch `canary`. The first program of its README works as printed. All 14 of its System V functions that were tried went into Canary without a change.

## 1. The profiles in one place, on the main branch

**Mostly done** on 31 December 2026: CN01 and EH02 are on `main`, and the README lists both, says what "accepted" means there, and leads to Canary and Humboldt. What follows is how it was.

The README names two families. CN01, the rules of Canary, is on a branch, and EH02, the machine code of Humboldt, is described only in Humboldt. The README mentions neither language. **Done when** a page on `main` lists every profile with one line on what "accepted" means there, and leads to Humboldt and Canary. Canary's links to the branch can then follow.

## 2. One meaning for the exit status

`check` says no with 1, `emperor-fold check` with 2. See [the exit status](../words.md#the-exit-status). **Done when** both say no with 1 and trouble with 2.

## 3. A contract beside each function

To bring one of the `.bin` files into Canary, somebody has to read the specification, write the contract, and rename the file, because its name has to be that of a function: `pair-sysv.bin` cannot be. **Done when** a loop over the System V files calls `canary adopt` on each with a contract that lies beside it, and all are accepted.

## 4. A failure that can be seen

`check 11` with the first program says nothing and ends with 1. A reader who follows the README sees two silent commands. **Done when** the README shows `echo $?`, or leads to Splendida for the reason.
