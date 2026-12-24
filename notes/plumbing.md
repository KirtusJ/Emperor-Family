# What it takes to use Emperor, Splendida, Humboldt and Canary together

On 24 December 2026 somebody built a small kernel, Tern, that boots from a floppy image and uses one function of eleven bytes from the family: is this duration at most 7,812,500 nanoseconds? Humboldt wrote the bytes, Emperor and Splendida judged them, Canary checked them and wrote the object file. It worked. Their verdict on the way there:

> There is still considerable integration plumbing. Python, Bash, GNU binutils, GCC, Rust, object extraction, linking and independent byte comparisons.

Kernel, boot sector and C are their own. This is what the family itself asked of them, read from their script and tried again here.

| They needed | For | It goes away when |
|---|---|---|
| Rust: `rustc` once, `cargo` twice | Emperor's checker, Splendida and Canary have to be built first | each is a program that Humboldt runs, or a file that is ready. For Canary this is step 8 of the [plan for 0.2](https://github.com/KirtusJ/Canary/blob/foundation/plan/07_Work.md). For Emperor and Splendida nobody has planned it |
| `objcopy` | to take the function out of Canary's object file and see that no byte was changed | Canary writes the plain bytes of a function as well. In 0.2 no tool changes a checked byte, and a module says where each function stands |
| `nm`, `objdump` | to see that nothing else is in the object file, and that a linker changes nothing in it | the command says so itself: which names, how many relocations |
| Python, 150 lines | to start seven programs, carry bytes from one to the other, and compare answers | one Humboldt program can do this, as [`brand/check`](../brand/check.hn) here does its part |
| Git at four fixed commits | so that the four fit each other | there is one list of versions that belong together |
| A JSON file beside the bytes | the contract | 0.2 has it in the module |

**Done when** a function of this kind goes from its rule to a checked object file with `humboldt` as the only program that was installed, in one command, and the answer names what each of the four has said.

Two more things their work shows:

- **Both wrong thresholds passed Canary.** One was a nanosecond too low, one too high. Canary promised that the function stays in its memory, ends, and gives 0 or 1, and that was true. Emperor and Splendida refused both and named the first duration at which they differ. So the four are not four opinions on one question, and a page that shows them together should say who answers what.
- **It was used without us.** Nobody here helped, and the pages were enough. What was missing was not explanation.
