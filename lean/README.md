# Lean checks for *The price of a hidden permutation*

The two files use Lean 4.37.0-rc1 and Mathlib at commit
[`2dc7c52a6121`](https://github.com/leanprover-community/mathlib4/commit/2dc7c52a612156bc7b283c0c429483a9529a5d29).
Section 7 of version 4 describes the scope of the checks.

## Theorem 3

[`PlanePrinciple.lean`](PlanePrinciple.lean) deduces the shortest path formula
from the four hypotheses in `PlanePrice`. They give a lower bound from the
identity list, an upper bound through any point of the convex hull, a comparison
with a larger controller and the reflected strip formula (O4). These hypotheses
are inputs to the proof.

The main results are `PlanePrinciple.PlanePrice.price_eq_shortest_path` and
`PlanePrinciple.PlanePrice.price_eq_delta`.

## Example 22 and Theorem 23

[`DueQuestioni.lean`](DueQuestioni.lean) imports `PlanePrinciple` and checks
six conditional deductions in the namespace `TwoQuestions`.

| Declaration | What it checks |
|---|---|
| `example22` | The final bound in Example 22 from the width and midpoint hypotheses |
| `offset_margin` | The separation inequality for translated supports with distinct normals |
| `small_fraction` | One positive step satisfying finitely many linear constraints |
| `short_segment` | Extension of the comparison from a short reflected segment to the full wire |
| `crossing` | The convexity argument for a segment meeting the hull |
| `remove_loss` | Removal of the final error as the displacement tends to zero |

The tensor constructions, the spectral selection, the construction of the
enlarged controller and the limits in the number of lanes remain in the paper.
The finite Python tests are separate from these Lean proofs.

## Reproduce the checks

With `elan` installed, run the following in this directory. The first command
downloads the prebuilt Mathlib cache, which can require several gigabytes.

```sh
lake exe cache get
lake build
lake env lean DueQuestioni.lean
```

The last command prints the axioms used by the six new declarations. To
inspect the two results for Theorem 3 as well, save this as `Ax.lean` in the
same directory and run `lake env lean Ax.lean`.

```lean
import PlanePrinciple
#print axioms PlanePrinciple.PlanePrice.price_eq_shortest_path
#print axioms PlanePrinciple.PlanePrice.price_eq_delta
```

All eight declarations use only `propext`, `Classical.choice` and `Quot.sound`
as axioms. The mathematical hypotheses appear as explicit parameters.
