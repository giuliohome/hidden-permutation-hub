# Lean checks for *Hidden permutations and free copies in the asymptotic spectrum of tensors*

Giulio Chessa

Section 7 describes the scope of these checks. Each file states its assumptions
explicitly. The spectral extension and selection arguments, the full tensor
restrictions and the asymptotic estimates are given in the paper.

| File | Part of the paper | What Lean checks |
| --- | --- | --- |
| [CubeMatching.lean](CubeMatching.lean) | Section 3 | Entrywise difference and contraction identities, a block permutation from occurrence bijections, and recovery of both letter arrays. |
| [TwoSites.lean](TwoSites.lean) | Sections 4 and 5 | The segment criterion and the stability estimate under the stated copositive, metric and price inequalities. |
| [TwoSitesFollowup.lean](TwoSitesFollowup.lean) | Sections 4 and 6 | The mesh limit, the equalities in Remark 13 and the trapezoid calculation under the stated bounds. |

## Reproduce the checks

Install [elan](https://github.com/leanprover/elan) and run the following
commands from the root of this repository. The first Lake command downloads
the prebuilt Mathlib cache.

```sh
cd free-copies/lean
lake exe cache get
lake build
```

The project uses Lean 4.37.0-rc1 and
[Mathlib at 2dc7c52a6121](https://github.com/leanprover-community/mathlib4/commit/2dc7c52a612156bc7b283c0c429483a9529a5d29).
The default target builds all three modules. To check a single file, run
`lake env lean CubeMatching.lean` in the same directory, substituting the
desired filename.
