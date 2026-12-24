# What makes the family

Measured from Emperor, Splendida and Humboldt, and followed by Canary.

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

[`render.py`](https://github.com/KirtusJ/Canary/blob/claude-2/brand-and-edges/design/render.py) in Canary draws all of it from one list of contours. A new member can begin there and change the bird.

## Measure it

```sh
python3 brand/check.py ../Emperor ../Splendida ../Humboldt ../Canary
```

It names every difference. Eight small changes were made on purpose to see whether it notices them, among them a ground six steps bluer and letters eight pixels lower. It noticed all eight.

[`portrait.py`](portrait.py) puts the emblems side by side from clones of the four repositories.

## Where the bird stops

The bird stands at the head of a README and in the folder with the artwork. It stays out of commands, messages, formats, proofs, tests and reviews. Whoever reads a refusal wants to know what is wrong, and whoever relies on a promise wants to read it without a wink. The relation goes one way: a page about the bird may say what the project does, and a page about safety does not mention the bird.
