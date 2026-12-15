# Lean verification of Theorem 3

`PlanePrinciple.lean` proves Theorem 3 of the paper (the principle in the plane for every
controller) from four hypotheses on the normalized price, stated as the structure `PlanePrice`:
the lower bound given by the identity list, the upper bound through any point of the hull, the
lemma on a larger controller, and statement (O4) of the paper for an arbitrary line. These four
hypotheses are what the paper takes from OpenAI's manuscript; they are not proved here. The docstring
at the top of the file says exactly what is proved.

Main results: `PlanePrinciple.PlanePrice.price_eq_shortest_path` and
`PlanePrinciple.PlanePrice.price_eq_delta`.

## Checking it

Lean 4 `v4.37.0-rc1` with Mathlib (any recent Mathlib should do; lemma names may need small
adjustments on older versions). With a Lake project whose `lakefile.toml` contains

```toml
[[require]]
name = "mathlib"
scope = "leanprover-community"

[[lean_lib]]
name = "Problems"
roots = ["PlanePrinciple"]
```

and the file at the root of the project:

```
lake exe cache get
lake build PlanePrinciple
```

To check the axioms, put the following in a file `Ax.lean` and run `lake env lean Ax.lean`:

```lean
import PlanePrinciple
#print axioms PlanePrinciple.PlanePrice.price_eq_shortest_path
#print axioms PlanePrinciple.PlanePrice.price_eq_delta
```

Expected output: both depend on `[propext, Classical.choice, Quot.sound]` only.
