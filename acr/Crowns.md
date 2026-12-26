# Crown review · 26 December 2026

The owner changed the visual rule for both penguins. The earlier [recognition study](Questions.md) used different drawings. No human recognition rate is claimed here.

| Claim | Test and result |
|---|---|
| Charlotte appears alone on Empress | The default README showed the double portrait. [Empress #2](https://github.com/KirtusJ/Empress/pull/2) uses the solo artwork from #1 and her pink and silver crown. Both themes show one bird. |
| The Emperor wears his crown | [Emperor #8](https://github.com/KirtusJ/Emperor/pull/8) restores his purple and gold crown in both wordmarks, the mascot and the icon. |
| The lettering survived | Compared columns 440 through 1439 of both themes with the base artwork from Emperor at 2734ae2 and Empress at 4c5987c. Zero pixels differed in each comparison. |
| The family shows both crowns | Rebuilt the named lineup and the ice scene in both themes with Humboldt. Inspected the compositions and repeated the build. All four files matched byte for byte. |
| Passing the family checker proves the crown is present | **Refuted.** Replaced Charlotte’s mascot with the uncrowned original in a separate copy and regenerated its local checksums. The ordinary checker still passed. The independent [reference hashes](../brand/crowns.sha256) rejected the substitution. |

The hashes identify these reviewed files exactly. A harmless change in PNG compression can also change a hash. Inspect any replacement before updating the record.
