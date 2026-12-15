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

This folder is a Lake project: `lean-toolchain` (Lean 4 `v4.37.0-rc1`), `lakefile.toml` and
`lake-manifest.json` pin Mathlib to the revision used for the check
(`2dc7c52a612156bc7b283c0c429483a9529a5d29`). With `elan` installed, from this folder:

```
lake exe cache get
lake build
```

The first command downloads the prebuilt Mathlib (several GB); the second compiles the file in a
few seconds. The configuration was written after the check, which was run from a Lake project
with the same Mathlib revision; other recent Mathlib revisions should work, with at most small
changes of lemma names.

To check the axioms, put the following in a file `Ax.lean` and run `lake env lean Ax.lean`:

```lean
import PlanePrinciple
#print axioms PlanePrinciple.PlanePrice.price_eq_shortest_path
#print axioms PlanePrinciple.PlanePrice.price_eq_delta
```

Expected output: both depend on `[propext, Classical.choice, Quot.sound]` only.
