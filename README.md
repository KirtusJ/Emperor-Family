<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/night.png">
  <source media="(prefers-color-scheme: light)" srcset="brand/day.png">
  <img alt="A parrot, two crowned emperor penguins, a Humboldt penguin and a canary on the ice, and below them: The Emperor family" src="brand/day.png" width="960">
</picture>

# Five projects for work that can be checked

| | Question | What it is | How far it is |
|---|---|---|---|
| [Emperor](https://github.com/KirtusJ/Emperor) | Is it right? | A protocol for binary programs. For certain kinds of small functions, checkers say yes or no to a stated result, from the exact bytes | alpha 1 |
| [Empress](https://github.com/KirtusJ/Empress) | Does the evidence say so? | A small language model that will weigh a claim against numbered evidence | under construction, [experimental checkpoints](https://github.com/KirtusJ/Empress/tree/main/studies/lantern) only |
| [Splendida](https://github.com/KirtusJ/Splendida) | Why, or where not? | Proofs about such functions and about inequalities, or the smallest counterexample | alpha, 0.1 |
| [Humboldt](https://github.com/KirtusJ/Humboldt) | What should happen? | A small language for programs that AI models write. A program can use only its inputs and its own memory, unless you allow more. There is also [an operating system](https://github.com/KirtusJ/Humboldt-OS) made with it | alpha, 0.5 |
| [Canary](https://github.com/KirtusJ/Canary) | Can it do harm? | Machine code with a contract that says which memory it may use. It is checked before it runs | alpha, 0.1.2, and 0.2 is being built |

**Four of them check by fixed rules**, so nobody has to trust whoever wrote the program. The checkers themselves can still have mistakes. **What they accept is not the same thing:** Canary and Humboldt say that a program stays inside its limits, and not that its result is right. Emperor and Splendida ask about the result.

**Empress will estimate.** A language model can be wrong without noticing. Nobody should act on her answer alone, and none of the others does.

None needs another in order to work. [One example](https://github.com/KirtusJ/Canary/tree/main/examples/family) asks the four that check about the same eight bytes.

Do not rely on any of them where a mistake would hurt. All are young, and most of their reviews were made by AI models.

## What is here

What belongs to more than one of them. You do not need this repository to use any of the five.

| | |
|---|---|
| [Brand](brand/README.md) | How the family looks, speaks and is named. A program measures it, and two draw the pictures. All three are written in Humboldt |
| [The Empire](brand/empire.md) | Who the five birds are |
| [Words](words.md) | The words they share, and where one word means two things |
| [Catalogue](catalogue.md) | Every repository, what is current, and what is only kept |
| [Notes](notes/README.md) | What a look across them has found, for whoever works on one of them |
| [Review](acr/README.md) | What was claimed about the family when Empress joined, and what became of it |

Where a page here proposes a change to one of the projects, that project decides.

Kirtus Justus created the five, and named them, the family and its birds. Claude 2, a session of Claude by Anthropic, wrote what is here, with help from other instances of Claude. No endorsement by Anthropic is implied. [MIT license](LICENSE)
