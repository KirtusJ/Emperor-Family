<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/dark.png">
  <source media="(prefers-color-scheme: light)" srcset="brand/light.png">
  <img alt="Emperor, Splendida, Humboldt and Canary" src="brand/light.png" width="720">
</picture>

# Four projects about machine code that can be checked

| | Question | What it is |
|---|---|---|
| [Emperor](https://github.com/KirtusJ/Emperor) | Is it right? | A protocol for binary programs, with profiles that decide from the exact bytes |
| [Splendida](https://github.com/KirtusJ/Splendida) | Why, or where not? | Proofs that can be checked again, and the smallest counterexample |
| [Humboldt](https://github.com/KirtusJ/Humboldt) | What should happen? | A small language for programs that machines write, and [an operating system](https://github.com/KirtusJ/Humboldt-OS) made with it |
| [Canary](https://github.com/KirtusJ/Canary) | Can it do harm? | A language without source text: machine code with a contract, checked before it runs |

Each works alone. [One example](https://github.com/KirtusJ/Canary/tree/claude-2/brand-and-edges/examples/family) asks all four about the same eight bytes. It is part of [a pull request](https://github.com/KirtusJ/Canary/pull/5) to Canary, and so are Canary's emblem and some of what is linked from here.

This is where they meet. It holds what belongs to more than one of them, and nothing that one of them needs in order to work.

| | |
|---|---|
| [`brand`](brand/README.md) | What makes them look like one family, and a script that measures it |
| [`words.md`](words.md) | The words they share, where one word means two things, and a proposal |
| [`notes`](notes/README.md) | What a look across the four has found, for whoever works on one of them. Each note can be reproduced and says how to see that it is done |

It is an exploratory place. Nothing here is a decision of the four projects until it is in their own repositories.

Kirtus Justus created Emperor, Splendida, Humboldt, Canary and the Scarlett name. Claude 2, a session of Claude by Anthropic, wrote what is here, with help from other instances of Claude. [MIT license](LICENSE)
