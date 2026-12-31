# Catalogue

Every repository that belongs to the family, looked at on 24 December 2026 (UTC), and Emperor, Humboldt and Canary again on 31 December. What changes quickly stands in the repositories themselves.

## The five

| | Front page | How it is built | Look | Reviews | Who helped |
|---|---|---|---|---|---|
| [Emperor](https://github.com/KirtusJ/Emperor) | alpha 1 | no build, some checkers in Rust, C and Python | [design](https://github.com/KirtusJ/Emperor/blob/main/design/README.md) | [review](https://github.com/KirtusJ/Emperor/tree/main/review) | [acknowledgements](https://github.com/KirtusJ/Emperor/blob/main/ACKNOWLEDGEMENTS.md) |
| [Empress](https://github.com/KirtusJ/Empress) | being built | Python, with a runtime to come | [design](https://github.com/KirtusJ/Empress/blob/main/design/README.md) | [acr](https://github.com/KirtusJ/Empress/tree/main/acr) | in the README |
| [Splendida](https://github.com/KirtusJ/Splendida) | 0.1.0 | Cargo, Lean for some of the proofs | [design](https://github.com/KirtusJ/Splendida/blob/main/design/README.md) | [review](https://github.com/KirtusJ/Splendida/tree/main/review) | [acknowledgements](https://github.com/KirtusJ/Splendida/blob/main/ACKNOWLEDGEMENTS.md) |
| [Humboldt](https://github.com/KirtusJ/Humboldt) | 0.6.1 | builds itself | [design](https://github.com/KirtusJ/Humboldt/blob/main/design/README.md) | [acr](https://github.com/KirtusJ/Humboldt/tree/main/acr) | [acknowledgements](https://github.com/KirtusJ/Humboldt/blob/main/ACKNOWLEDGEMENTS.md) |
| [Canary](https://github.com/KirtusJ/Canary) | 0.2.0-alpha and 0.1.2, both on `main` | 0.2.0-alpha with Humboldt, 0.1.2 with Cargo | [design](https://github.com/KirtusJ/Canary/blob/main/design/README.md) | [acr](https://github.com/KirtusJ/Canary/tree/main/acr) | [acknowledgements](https://github.com/KirtusJ/Canary/blob/main/ACKNOWLEDGEMENTS.md) |

All have the MIT license.

**Begin with `main`.** Since 31 December 2026 the `main` of Emperor, Humboldt and Canary holds what had been spread over their branches:

| | On `main` now | It came from |
|---|---|---|
| Emperor | the profiles [CN01](https://github.com/KirtusJ/Emperor/tree/main/languages/contracts) for functions with a contract and [EH02](https://github.com/KirtusJ/Emperor/tree/main/languages/x86-64/cells) for programs in cells | `canary`, `humboldt-os`, `claude-2/family` |
| Humboldt | 0.6.1, with messages that lead to the repair | `v0.5.1`, `claude-2/alex` |
| Canary | 0.2.0-alpha, beside 0.1.2 | `foundation`, `compiled`, `library`, `claude-2/attacks-and-gate`, `claude-2/windows` |

## Beside them

| | |
|---|---|
| [Emperor-Family](https://github.com/KirtusJ/Emperor-Family) | this one. Until 24 December 2026 it was called Scarlett-Family |
| [Humboldt-OS](https://github.com/KirtusJ/Humboldt-OS) | an operating system made with Humboldt. It belongs to Humboldt and has no emblem of its own in the family |
| [Tailorbird-OS](https://github.com/KirtusJ/Tailorbird-OS) | an operating system in which a model works and a person decides. Its kernel is in Canary, its programs in Humboldt. Its bird is Taylor. 0.9, for trying out (25 December 2026) |
| [Macaw](https://github.com/KirtusJ/Macaw) | an editor for pictures in which everything is a line of text, in Canary and Humboldt. Its bird is Rodrick. An alpha (25 December 2026) |
| [acr-protocol](https://github.com/KirtusJ/acr-protocol) | the way the reviews are made. Older than the family and used by others as well |

## Kept, and no longer worked on

They stay because pages of today point to exact versions in them. New work does not go there.

| | Followed by | Still needed for |
|---|---|---|
| [emperor-lang](https://github.com/KirtusJ/emperor-lang) | Emperor | nothing here points to it |
| [emperor-x86-64](https://github.com/KirtusJ/emperor-x86-64) | Emperor, under `languages/x86-64` | five places in Emperor and Splendida that name the first experiment, at a fixed version |
| [Puffin](https://github.com/KirtusJ/Puffin) | Empress | the comparison in the review of Empress |

None of the three says so on its own front page. A visitor who finds one takes it for the current one. One sentence at the top of each would do, and archiving them would make it plain. Both are for Kirtus Justus to decide.

## Branches

A branch whose work is on `main` can go without losing anything. Counted against `main` on 31 December 2026:

| | Branches beside `main` | All on `main` already | Something of their own |
|---|---:|---:|---|
| Emperor | 41 | 38 | `experiment/inventory-alpha`, `experiments/checked-live-swap`, `research/ordinary-frames`, all three experiments |
| Splendida | 24 | 21 | `claude-2/family`, `experiments/retained-fold`, `research/ordinary-frames` |
| Humboldt | 8 | 5 | `claude-2/serve-after-a-failure`, `next`, `try-0.3`. `main` has the same work in other commits |
| Canary | 13 | 11 | `claude/discover-answer`, a repair that is [proposed](https://github.com/KirtusJ/Canary/pull/18). `claude/rows-machine-code-bodies`, whose work `main` has in another commit |
| Empress | 3 | 2 | `claude-2/family` |

None was deleted. Some have a colleague at work on them, and a review may name one.

## Every member has

- a README that begins with the wordmark and says what the project claims and how far it is,
- `LICENSE`, and a page or paragraph about who helped,
- `design/` as [the brand](brand/README.md) describes it,
- a folder with its reviews, the bad news included,
- one line that leads here.

The look [can be measured](brand/README.md#measure-it). The line that leads here is on the `main` of every member but Splendida, whose branch `claude-2/family` has it.
