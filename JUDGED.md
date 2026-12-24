# How it was judged

On 24 December 2026, by its author, with programs that are not part of what is shipped: Emperor's and Splendida's originals in Rust, a second reader of rules in Python, GNU's tools, and the processor itself. They are in [`judges`](judges). Every count below is from the texts as they are here.

A part only gets bytes. It is never told where they come from. So the same functions were asked about good code, about good code with something changed, and about noise.

## The two libraries against the originals

The same cases went to the Rust originals and to `emperor.txt` and `splendida.txt`. The answers were compared byte for byte: yes or no, but also the reason and the place of a refusal, the whole table of an accepted function with all 65,536 steps, the certificate, and the least counterexample.

@TABLE@

What was found on the way, and is repaired:

@FOUND@

## Would these judges notice a mistake?

`judges/faults.py` changes one sign or one number in a library, a few hundred times, and asks the judges again.

@FAULTS@

## The rule reader

This is the part that no other part can check, because it says what was asked. `judges/rules.py` has a second reader of rules, written from the help text in Python. It also counts directly in random inputs, by what the words mean, without states. @RULES@

## The whole command

`judges/whole.py` makes a random rule, lets the command write the code, changes some of it, and hands it in again.

@WHOLE@

For each answer it asked: do the original commands `check`, `emperor-fold`, `splendida` and `splendida-fold` say the same, with the same evidence byte for byte? Does the command `canary`, asked alone, say the same? Do `objcopy`, `nm` and `readelf` find exactly these bytes, one name and no relocation? Then everything the original of Emperor accepted ran on the processor: does it give what the rule says, also when the input is cut in two? If Splendida said no: does it really give the wrong number on the input that was named, and is it right on every shorter one (all inputs of up to 2 bytes, sometimes 3)?

@REST@

## What was not judged

- No other person has looked at it. All judges above were written by the author of the parts.
- Windows: no file for it was run.
- The rules of EF01 and of the thresholds were taken from the originals in Rust. If an original is wrong, this is wrong in the same way.
- Canary's part was not judged here, only that the command passes on what Canary says.
- How long the slowest inputs take. The longest rule tried has 256 bytes.
