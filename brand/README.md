# The brand of the Emperor family

First edition, 24 December 2026. Crown update, 26 December 2026. It is preliminary: what stands here holds until Kirtus Justus changes it. The look was measured from Emperor, Splendida and Humboldt, and Canary and Empress follow it. Who the birds are is on [another page](empire.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.png">
  <source media="(prefers-color-scheme: light)" srcset="light.png">
  <img alt="Emperor and Empress in their crowns, followed by Splendida, Humboldt and Canary" src="light.png" width="960">
</picture>

## In one sentence

| | Say |
|---|---|
| The family | Five projects for work that can be checked. |
| Emperor | A protocol for binary programs that decides from the exact bytes. |
| Empress | A small language model for checking claims against evidence. |
| Splendida | Proofs that can be checked again, and the smallest counterexample. |
| Humboldt | A small language for programs that machines write. |
| Canary | Machine code with a contract, checked before it runs. |

## Names

| Say | For |
|---|---|
| the Emperor family | the five projects together. This is the name for the outside |
| Emperor, Empress, Splendida, Humboldt, Canary | one project each. "Emperor" alone never means the family |
| the Emperor, Charlotte, Scarlett, Alex, Fridtjof | the birds, never a piece of software |
| the Empire | where the birds live. In stories and pictures only |
| `Emperor-Family` | this repository |

**Emperor and Empress** differ by three letters. In a sentence with both, say what each is: "Emperor, the protocol" and "Empress, the language model". Never shorten either.

**Others have some of these names too.** Where it could matter, say what is meant:

| | Not to be mixed up with | Then write |
|---|---|---|
| Empress | the [Empress database](https://en.wikipedia.org/wiki/Empress_Embedded_Database), sold under this name since the 1980s | Empress, the language model |
| Canary | canary releases, stack canaries, Chrome Canary, Canarytokens | Canary, the machine-code language |
| Humboldt | the universities and foundations of that name | Humboldt, the language |

Whether a name can be protected or is too close to another is a question for a lawyer, and nobody has asked one.

Three things are easily misspelled:

- **Fridtjof** has a d in the middle and a j before the o, like Fridtjof Nansen, whose ship the *Fram* was.
- **Scarlett** with two t is the parrot. She is older than this family: Kirtus Justus's research carries her name too, as Scarlett Research. **Scarlet** with one t is the colour.
- **Alex** is the penguin. Humboldt is the language, the man, and the species.

## How it speaks

- **Say what a project claims, and in the same breath how far that goes.** "Accepted" is never "correct" where it only means "does no harm".
- **Keep checking and estimating apart.** Emperor, Splendida, Humboldt and Canary check. Empress estimates. Say "weighs", "suggests" or "answers" of her, and not "proves", "decides" or "verifies".
- **Say what is not finished** where somebody decides whether to use it, and not further down.
- **Give the number and where it is from.** No "fast", "tiny" or "secure" alone.
- **Plain words.** No tripwire, throne or realm in a sentence about software.

## A member has

| File | |
|---|---|
| `design/mascot.png` | 512 × 512, transparent. The bird fills at least 84 % of the width and the height |
| `design/icon.png` | 64 × 64, transparent, the same drawing |
| `design/light.png`, `design/dark.png` | 1440 × 360. The emblem and the name on the two grounds |
| `design/SHA256SUMS` | the digests of these files |
| `design/README.md` | the bird, what is special about it, the files and the colours |

The README begins with the wordmark, 720 wide, light or dark as the reader has it. The title below it says what the project claims, and does not repeat the name.

## The look

- **A real bird**, recognisable by its field marks and without clothes. It looks to the right. Penguins are shown to the chest, birds that fly are shown whole and without legs.
- **Raised enamel.** Each field is a plate with a rounded edge. The light comes from above left. A dark line, `#143754` to `#081528`, runs around the bird, and around that an edge of ice, `#d6f4f5` to `#93cacc`.
- **One thing nobody else has.** Emperor has two cuts in the back, Humboldt a chest band drawn as an isotherm, Splendida the colours of a scarlet-chested parrot, Canary the light bar on a golden wing. Empress has a slender neck, a ring around the eye that is drawn out a little, and lilac on the bill.
- **Charlotte is smaller than the Emperor** wherever the two stand together, about 78 to 100. In her own emblem and wordmark she fills the space as the others do.
- **Crowns.** The Emperor wears purple and gold. Charlotte wears pink and silver. Each appears alone in the project wordmark and icon, and both wear their crowns in the family pictures.
- **Grounds.** Light runs from `#f2f5f4` to `#fffcf5`, dark from `#142f45` to `#081726`.
- **Letters.** Libre Bodoni Regular under the SIL Open Font License, `#102437` on light and `#f8f6ef` on dark, standing on line 239.

The [Emperor](https://github.com/KirtusJ/Emperor/tree/main/design) and [Empress](https://github.com/KirtusJ/Empress/tree/main/design) artwork folders include the crown layers and publication scripts. [Canary](https://github.com/KirtusJ/Canary/blob/main/design/render.py) provides a starting point for drawing a new bird.

One colour for each, where a chart or a diagram has to tell them apart. Each is taken from the emblem. They were chosen so that they stay apart for people who lack one of the three kinds of cones in the eye, which their most striking colours do not: the Emperor's gold and the canary's yellow are too close. Write the name beside them all the same, and give the yellow an outline on a light ground:

| Emperor | Empress | Splendida | Humboldt | Canary |
|---|---|---|---|---|
| `#315588` | `#d77fd0` | `#df3d30` | `#503a3c` | `#fbc820` |

## Measure it

With clones of the five beside this one:

```sh
chmod +x ../Humboldt/humboldt
../Humboldt/humboldt run brand/check.hb =Emperor,Empress,Splendida,Humboldt,Canary --read ..
```

[`check`](check.hn) names every difference and ends with 1 if there is one. A name is that of a folder inside the one behind `--read`. A new member is measured in the same way. The program can read what is in that folder and nothing else.

The checker measures layout and file consistency. It also accepts an uncrowned bird with matching local digests. To compare both sets of images with the [reviewed crown artwork](../acr/Crowns.md), run `(cd .. && sha256sum -c Emperor-Family/brand/crowns.sha256)` from this repository.

It replaced a Python program, and both were given the same 190 changed copies, among them a ground six steps bluer and letters eight pixels lower. They wrote the same lines and ended with the same status each time. Where a picture is damaged the Python program stopped with an error, and this one says that the picture cannot be read.

## Draw them together

[`portrait`](portrait.hn) puts the emblems side by side with their names and writes [`light.png`](light.png) and [`dark.png`](dark.png). [`empire`](empire.hn) puts them on the ice, by [day](day.png) and by [night](night.png). Use the first where somebody has to find the right project, the second where the family as a whole is meant. Libre Bodoni is an input and is not included here. [acr-protocol](https://github.com/KirtusJ/acr-protocol/tree/main/docs) has it with its license.

```sh
../Humboldt/humboldt run brand/portrait.hb ../acr-protocol/docs/LibreBodoni-Regular.ttf --read .. --write brand
../Humboldt/humboldt run brand/empire.hb ../acr-protocol/docs/LibreBodoni-Regular.ttf --read .. --write brand
```

All three are written in [Humboldt](https://github.com/KirtusJ/Humboldt), as a program (`.hb`) and its text (`.hn`). What draws is in [`draw.txt`](draw.txt): shapes, emblems in any size, and letters from the outlines of the font, except those that are made of other letters, such as the ones with accents. What reads and writes PNG is in [`png.txt`](png.txt). After a change to a text, make them again:

```sh
../Humboldt/humboldt make brand/check.hn
../Humboldt/humboldt make brand/portrait.hn
../Humboldt/humboldt make brand/empire.hn
```

[A workflow](../.github/workflows/check.yml) does all of this after each change here, and compares the results with the files in this folder. It does not notice when one of the five changes, until it runs again.

## Where the bird stops

The bird stands at the head of a README and in the folder with the artwork. It stays out of commands, messages, formats, proofs, tests and reviews. Whoever reads a refusal wants to know what is wrong, and whoever relies on a promise wants to read it without a wink. The relation goes one way: a page about the bird may say what the project does, and a page about safety does not mention the bird.
