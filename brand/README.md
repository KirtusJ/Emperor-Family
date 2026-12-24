# What makes the family

Measured from Emperor, Splendida and Humboldt, and followed by Canary. Who the birds are, and what everything is called, is on [another page](empire.md).

## A member has

| File | |
|---|---|
| `design/mascot.png` | 512 × 512, transparent. The bird fills at least 84 % of the width and the height |
| `design/icon.png` | 64 × 64, transparent, the same drawing |
| `design/light.png`, `design/dark.png` | 1440 × 360. The emblem and the name on the two grounds |
| `design/SHA256SUMS` | the digests of these files |
| `design/README.md` | the bird, what is special about it, the files and the colours |

The README begins with the wordmark, 720 wide, light or dark as the reader has it. The title below it says what the project claims, and does not repeat the name.

## The drawing

- **A real bird**, recognisable by its field marks and without clothes. It looks to the right. Penguins are shown to the chest, birds that fly are shown whole and without legs.
- **Raised enamel.** Each field is a plate with a rounded edge. The light comes from above left. A dark line, `#143754` to `#081528`, runs around the bird, and around that an edge of ice, `#d6f4f5` to `#93cacc`.
- **One thing nobody else has.** Emperor has two cuts in the back, Humboldt a chest band drawn as an isotherm, Splendida the colours of a scarlet-chested parrot, Canary the light bar on a golden wing.
- **Grounds.** Light runs from `#f2f5f4` to `#fffcf5`, dark from `#142f45` to `#081726`.
- **Letters.** Libre Bodoni Regular under the SIL Open Font License, `#102437` on light and `#f8f6ef` on dark, standing on line 239.

[`render.py`](https://github.com/KirtusJ/Canary/blob/main/design/render.py) in Canary draws all of it from one list of contours. A new member can begin there and change the bird.

## Measure it

With clones of the four beside this one:

```sh
chmod +x ../Humboldt/humboldt
../Humboldt/humboldt run brand/check.hb =Emperor =Splendida =Humboldt =Canary --read ..
```

[`check`](check.hn) names every difference and ends with 1 if there is one. A name is that of a folder inside the one behind `--read`. There can be up to four, and a new member is measured in the same way. The program can read what is in that folder and nothing else.

It replaces a Python program, and both were given the same 190 changed copies, among them a ground six steps bluer and letters eight pixels lower. They wrote the same lines and ended with the same status each time. Where a picture is damaged the Python program stopped with an error, and this one says that the picture cannot be read.

## Draw them together

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.png">
  <source media="(prefers-color-scheme: light)" srcset="light.png">
  <img alt="Emperor, Splendida, Humboldt and Canary" src="light.png" width="720">
</picture>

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

[A workflow](../.github/workflows/check.yml) does all of this after each change here, and compares the results with the files in this folder. It does not notice when one of the four changes, until it runs again.

## Where the bird stops

The bird stands at the head of a README and in the folder with the artwork. It stays out of commands, messages, formats, proofs, tests and reviews. Whoever reads a refusal wants to know what is wrong, and whoever relies on a promise wants to read it without a wink. The relation goes one way: a page about the bird may say what the project does, and a page about safety does not mention the bird.
