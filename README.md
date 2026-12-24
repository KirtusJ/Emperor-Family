<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/night.png">
  <source media="(prefers-color-scheme: light)" srcset="brand/day.png">
  <img alt="A parrot, two emperor penguins, a Humboldt penguin and a canary on the ice, and below them: The Emperor family" src="brand/day.png" width="960">
</picture>

# Five projects for work that can be checked

| | Question | What it is | How far it is |
|---|---|---|---|
| [Emperor](https://github.com/KirtusJ/Emperor) | Is it right? | A protocol for binary programs, with profiles that decide from the exact bytes | alpha 1 |
| [Empress](https://github.com/KirtusJ/Empress) | Does the evidence say so? | A small language model that is to weigh a claim against numbered evidence | being built, no trained model yet |
| [Splendida](https://github.com/KirtusJ/Splendida) | Why, or where not? | Proofs that can be checked again, and the smallest counterexample | 0.1 |
| [Humboldt](https://github.com/KirtusJ/Humboldt) | What should happen? | A small language for programs that machines write, and [an operating system](https://github.com/KirtusJ/Humboldt-OS) made with it | alpha, 0.5 |
| [Canary](https://github.com/KirtusJ/Canary) | Can it do harm? | Machine code with a contract, checked before it runs | alpha, 0.1.2, and 0.2 is being built |

**Four of them check by a rule.** The same bytes always get the same answer, and nobody has to trust whoever wrote them. **Empress estimates.** She is a language model and can be wrong without noticing, so none of the others accepts anything on her word. She can say where to look.

Each works alone. [One example](https://github.com/KirtusJ/Canary/tree/main/examples/family) asks the four that check about the same eight bytes.

Do not rely on any of them where a mistake would hurt. All are young, and most of their reviews were made by AI models.

## What is here

This is where they meet. It holds what belongs to more than one of them, and nothing that one of them needs in order to work.

| | |
|---|---|
| [Brand](brand/README.md) | How the family looks, speaks and is named. A program measures it, and two draw the pictures. All three are written in Humboldt |
| [The Empire](brand/empire.md) | Who the five birds are |
| [Words](words.md) | The words they share, and where one word means two things |
| [Catalogue](catalogue.md) | Every repository, what is current, and what is only kept |
| [Notes](notes/README.md) | What a look across them has found, for whoever works on one of them |
| [Review](acr/README.md) | What was claimed about the family when Empress joined, and what became of it |

What stands here about a project is a proposal until it is in that project's own repository. The look and the names are Kirtus Justus's decisions.

Kirtus Justus created the five, and named them, the family and its birds. Claude 2, a session of Claude by Anthropic, wrote what is here, with help from other instances of Claude. No endorsement by Anthropic is implied. [MIT license](LICENSE)
