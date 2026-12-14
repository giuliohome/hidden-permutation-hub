# A hidden permutation is an entanglement hub

**A theorem about tensors, valid in every characteristic, that isolates the mechanism behind the
"reflection" step of OpenAI's proof of the extended Riemann hypothesis and identifies it with a
familiar phenomenon of quantum information.**

In December 2026 OpenAI released a manuscript, with a Lean formalization, of a proof of the Riemann
hypothesis for all Dedekind zeta functions. Its lower bound has one engine: revealing a *permuted*
copy of a word costs as much as if the copy sat at a mirror image, across the line where the
permutation is known.

This repository states that engine as a self-contained theorem, proves it with standard tools,
extends it to every alphabet and every field at the explicitly known spectral points, and explains it:
**a coherently controlled permutation turns its control into a hub.** Every wire from the data to the
output is routed through the site that holds the permutation, and what the two ends still share
directly is only the letter counts of the word.

Every number below is reproduced by a script in `scripts/`.

## The theorem

Three sites. $`K`$ holds a word $`Y\in[q]^n`$, $`S`$ holds a permutation $`\pi\in S_n`$, and $`V`$ holds
the permuted word:

```math
T_n=\sum_{\pi\in S_n}\ \sum_{Y\in[q]^n} e_Y\otimes e_\pi\otimes e_{\pi Y}.
```

A *spectral point* $`F`$ (Strassen) is monotone under local linear maps, multiplicative on tensor
products and additive on direct sums. A wire of dimension $`D`$ between two sites has $`F=D^{d}`$; the
exponent $`d`$ is the *distance* between the two sites as seen by $`F`$. OpenAI's manuscripts call
$`\log F`$, suitably scaled, a *price*.

**Theorem 1 (characteristic zero).** For every spectral point $`F`$ on the three sites,

```math
\log F(T_n)=\big(d(S,K)+d(S,V)\big)\,n\log q+O(\log n).
```

**Theorem 2 (every field, every alphabet).** Over any field and for any $`q\ge 2`$, the same formula
holds to leading order, $`\big(d(S,K)+d(S,V)\big)\,n\log q+o(n)`$, at every edge support functional.
These are the explicit spectral points known over arbitrary fields.

In words: the price of the permuted copy is the length of the **detour through the control**. A direct
wire from $`K`$ to $`V`$ would cost $`d(K,V)\,n\log q`$; hiding the permutation at $`S`$ replaces it by
two wires, $`K`$ to $`S`$ and $`S`$ to $`V`$.

## Proofs

**Theorem 1.** $`T_n`$ is the structure tensor of the action of the group algebra of $`S_n`$ on
$`(k^q)^{\otimes n}`$. By Wedderburn's theorem and Schur–Weyl duality it is, up to invertible maps on
each leg and a zero part,

```math
T_n\ \cong\ \bigoplus_{\lambda\vdash n,\ \le q\ \mathrm{rows}}\langle d_\lambda,d_\lambda,m_\lambda\rangle ,
```

a direct sum of matrix multiplication tensors: $`d_\lambda`$ is the dimension of the Specht module,
$`m_\lambda`$ that of the $`GL_q`$-module, and the control leg carries the $`d_\lambda\times d_\lambda`$
matrices. A matrix multiplication tensor is a product of three wires, so

```math
F(T_n)=\sum_\lambda d_\lambda^{\,d(S,K)+d(S,V)}\ m_\lambda^{\,d(K,V)} .
```

There are polynomially many $`\lambda`$, each $`m_\lambda`$ is polynomial in $`n`$, and the largest
$`d_\lambda`$ is $`q^{\,n-O(\log n)}`$ because $`\sum_\lambda d_\lambda m_\lambda=q^n`$. The same proof works in
characteristic larger than $`n`$.

**Theorem 2.** In characteristic $`p\le n`$ the group algebra is not semisimple and the decomposition
above is not available. Two recent theorems take its place.

- *Upper bound.* A support functional with weights $`\theta`$ is at most the product of the three
  flattening ranks raised to the powers $`\theta`$. The ranks of $`T_n`$ are at most $`q^{2n},q^n,q^n`$
  over any field, which gives exactly $`\big(d(S,K)+d(S,V)\big)\,n\log q`$.
- *Lower bound.* Let $`D`$ be a simple constituent of dimension $`m`$ of the $`S_n`$-module
  $`(k^q)^{\otimes n}`$. It is absolutely simple, so the group algebra maps onto all $`m\times m`$
  matrices acting on $`D`$, and $`T_n`$ restricts to $`\langle m,m,1\rangle`$. By the theorem of
  Alman, Li and Pratt the edge support functionals are spectral points over every field, so their value
  on $`T_n`$ is at least $`m^{\,d(S,K)+d(S,V)}`$.
- *Size of the largest constituent.* Coulembier, Ostrik and Tubbenhauer prove that the number $`b_n`$ of
  indecomposable summands of $`V^{\otimes n}`$ satisfies $`b_n^{1/n}\to\dim V`$ for $`GL_q`$ over any field,
  and that here $`b_n`$ is the sum of the dimensions of the simple modules $`D_\lambda`$ with at most $`q`$
  rows. There are at most $`(n+1)^q`$ of them, so the largest has dimension $`q^{\,n-o(n)}`$.

For the binary alphabet in characteristic 2 everything is explicit:

| $`n`$ | $`b_n^{1/n}`$ | $`(\max\dim D)^{1/n}`$ |
| --- | --- | --- |
| 16 | 1.696 | 1.604 |
| 64 | 1.890 | 1.852 |
| 256 | 1.965 | 1.951 |
| 1024 | 1.989 | 1.985 |
| 4096 | 1.997 | 1.996 |

## The entanglement reading

Over the complex numbers, normalise $`T_n`$ to a pure state of three parties:

```math
|T_n\rangle=\frac{1}{\sqrt{n!\,q^n}}\sum_{\pi,Y}|Y\rangle_K\,|\pi\rangle_S\,|\pi Y\rangle_V .
```

It is what one gets from $`n\log q`$ ebits shared by $`K`$ and $`V`$ after a **coherently controlled
permutation** of $`V`$'s half, the control being a uniform superposition held by $`S`$.

Schur–Weyl duality splits the state into sectors $`\lambda`$ with probability
$`p_\lambda=d_\lambda m_\lambda/q^n`$. In each sector it is a product of three maximally entangled pairs:

| Pair | Dimension | Size |
| --- | --- | --- |
| $`K`$ – $`S`$ | $`d_\lambda`$ | about $`q^n`$ |
| $`S`$ – $`V`$ | $`d_\lambda`$ | about $`q^n`$ |
| $`K`$ – $`V`$ | $`m_\lambda`$ | polynomial in $`n`$ |

Consequently, with $`I`$ the quantum mutual information,

```math
I(K:V)=H(p)+2\,\mathbb{E}_p[\log m_\lambda],\qquad I(K:S)=I(V:S)=2n\log q-I(K:V).
```

| $`q`$ | $`n`$ | $`I(K:S)=I(V:S)`$ | maximum $`2n\log_2 q`$ | $`I(K:V)`$ | classical leak $`H(\mathrm{type})`$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 32 | 54.99 | 64 | 9.01 | 3.55 |
| 2 | 128 | 244.00 | 256 | 12.00 | 4.55 |
| 2 | 512 | 1009.01 | 1024 | 14.99 | 5.55 |
| 3 | 27 | 66.21 | 85.59 | 19.37 | 6.46 |
| 3 | 81 | 231.09 | 256.76 | 25.67 | 8.05 |

(bits). The spectrum of the control behind these formulas is checked exactly, through its second and
third moments, for nine small cases.

What this says:

- **The control becomes a hub.** Before the permutation $`K`$ and $`V`$ share everything. After it, each
  is almost maximally correlated with $`S`$ and they are almost uncorrelated with each other.
- **Only the type leaks.** A random permutation hides a word except for its letter counts. The pair that
  survives between $`K`$ and $`V`$ lives exactly on the $`GL_q`$ multiplicity space, the quantum version
  of the type. For $`q=2`$ it carries about $`\tfrac32\log_2 n`$ bits.
- **The price is the entanglement structure.** A spectral point charges a pair by the distance between
  its ends. Two large pairs anchored at $`S`$ and a negligible pair from $`K`$ to $`V`$ give Theorem 1.
- **The process is reversible for whoever holds the control.** Undoing the controlled permutation needs
  $`S`$; without it the data and the output are decoupled. This is the mechanism of a private channel
  with permutations as keys.

**Positive characteristic.** There are no states over a finite field, but Theorem 2 says the routing
survives. The rate at which matrix multiplication, that is pairs through the hub, can be extracted is
the growth rate of the number of indecomposable summands of tensor powers. A theorem on tensor
categories in positive characteristic does the work that Schur–Weyl duality does over the complex numbers.

**An observation.** For the binary alphabet in characteristic 2 the constituents attached to the tilting
module $`T(2^k-1)`$ grow at rate $`2\cos(\pi/2^{k+1})`$: 1.4142, 1.8478, 1.9616, 1.9904 for $`k=1,2,3,4`$,
matched to four decimals. These numbers are quantum dimensions of the two-dimensional representation of
quantum $`SL_2`$ at roots of unity, in line with the higher Verlinde categories of Benson, Etingof and
Ostrik, which are built from the same tilting modules. Sector by sector, the routing rates of the hub
look like quantum dimensions.

## What it gives for the proof of the extended Riemann hypothesis

- **The gain of the reflection step, derived directly.** The manuscript's lower bound rests on the
  increase in price when a permuted copy is revealed while the permutation is held elsewhere. In the
  base configuration (one data site, one control site, one output site) Theorems 1 and 2 give that
  increase for every alphabet $`q`$, in characteristic zero for all spectral points and in characteristic
  $`q`$ at the edge points.
- **The reflection formula is the reflection principle.** The manuscript charges the distance from the
  data to the mirror image of the output. That is the length of the shortest path from the data to the
  output touching the line where the permutation is known: the shortest detour through the control.
- **Its worked values.** Data and control at the origin, output at $`(-1,1)`$: detour $`\sqrt2`$. Data
  already present at the output site, control on the horizontal axis: only the control travels, distance 1.
- **Its two "pages".** The manuscript realises the gain in a space made of two copies of the plane glued
  where the permutation is known. In the picture above the two pages are the two links, $`K`$ to $`S`$
  and $`S`$ to $`V`$, and the glued line is the hub.

**Roadmap.** The manuscript uses labels shared by several sites and price systems in the plane over
$`\mathbb{F}_q`$. The next steps on this line are: the shared-label version of Theorem 1, where the detour
should become the shortest path through the whole control locus; Theorem 2 beyond the edge points; and
the same treatment for the other controlled operation of the lower bound, multiplication by a bit.

## Why the control is a hub: non-commutativity

The proof of Theorem 1 uses nothing special about permutations.

**Proposition.** Let a finite group $`G`$ act linearly on $`M`$ over a field where the group algebra is
split semisimple, and let $`T=\sum_{g,x}e_x\otimes e_g\otimes e_{gx}`$. Then $`T`$ is a direct sum of
matrix multiplication tensors $`\langle d_i,d_i,m_i\rangle`$, one for each irreducible representation of
dimension $`d_i`$ occurring $`m_i`$ times in $`M`$, and every spectral point is

```math
F(T)=\sum_i d_i^{\,d(S,K)+d(S,V)}\ m_i^{\,d(K,V)} .
```

An abelian control has all $`d_i=1`$: the wire stays between $`K`$ and $`V`$ and nothing is routed. For
cyclic shifts of words the control flattening has rank $`n`$ and the price is $`d(K,V)\,n\log q`$. The
symmetric group acting on words is the opposite extreme: large $`d_i`$, polynomial $`m_i`$. How much of
a wire a controlled operation forces through its control is measured by the dimensions of the
irreducible representations involved.

## Status of each statement

| Statement | Status | Check |
| --- | --- | --- |
| Theorem 1 | proved above | `01_hub_formula.py`: Schur–Weyl bookkeeping; flattening ranks for $`q=2`$, $`n\le5`$ and $`q=3`$, $`n\le4`$ |
| Theorem 2 | proved above from two published theorems | `02_every_characteristic.py`: the binary case in characteristic 2, simple modules computed directly for $`n\le13`$ |
| Entanglement formulas | consequence of Theorem 1 | `03_entanglement.py`: exact second and third moments of the control, nine cases |
| Rates $`2\cos(\pi/2^{k+1})`$ | numerical observation | `02_every_characteristic.py`, $`k\le4`$ |
| Proposition on group actions | same proof as Theorem 1 | `04_abelian_control.py`: cyclic shifts |
| Reflection principle and worked values | elementary | `05_reflection.py` |
| Edge support functionals are spectral points over every field | Alman, Li, Pratt | cited |
| Growth of the number of summands | Coulembier, Ostrik, Tubbenhauer | cited |

We did not find Theorems 1 and 2 or the entanglement reading in the literature; the ingredients are standard.

## Reproducing the checks

Python 3.8 or later, no dependencies.

```
python scripts/run_all.py
```

## Sources

- OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions*,
  [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf);
  the reflection step is its section "Reflection by a controlled permutation".
- OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).
- A. Sutherland, [*The extended Riemann hypothesis: verification status*](https://math.mit.edu/~drew/erh).
- J. Alman, B. Li, K. Pratt, [*The edge of the asymptotic spectrum of tensors*](https://arxiv.org/abs/2604.01386).
- K. Coulembier, V. Ostrik, D. Tubbenhauer, [*Growth rates of the number of indecomposable summands in tensor powers*](https://arxiv.org/abs/2301.00885).
- M. Christandl, P. Vrana, J. Zuiddam, [*Universal points in the asymptotic spectrum of tensors*](https://arxiv.org/abs/1709.07851).
- P. Vrana, J. Zuiddam, [*The asymptotic spectrum of tensors is connected*](https://arxiv.org/abs/2611.34664).
- D. Benson, P. Etingof, V. Ostrik, [*New incompressible symmetric tensor categories in positive characteristic*](https://arxiv.org/abs/2003.10499).
- Earlier notes on the introductory sketch of the manuscript: [rh-slopes-torsion-notes](https://github.com/giuliohome/rh-slopes-torsion-notes).

## Authorship and license

By the repository owner, written with the assistance of Claude (an AI model by Anthropic).
Code under the MIT license; text under CC BY 4.0. Corrections are welcome: please open an issue.
