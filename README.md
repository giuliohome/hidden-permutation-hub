# A hidden permutation is an entanglement hub

**A theorem about tensors, valid over every field and for every spectral point, that isolates the
mechanism behind the "reflection" step of the proof of the extended Riemann hypothesis presented by
OpenAI, and
identifies it with a familiar phenomenon of quantum information.**

In December 2026 OpenAI released a manuscript, with a Lean formalization, of a proof of the Riemann
hypothesis for all Dedekind zeta functions. A key step of its lower bound: revealing a *permuted*
copy of a word costs as much as if the copy sat at a mirror image, across the line where the
permutation is known.

This repository states that engine as a self-contained theorem and proves it with two explicit
restrictions, for every alphabet, every field and every spectral point, when the permutation is held
at one site and the words are shared by any sets of sites. It explains it: **a coherently controlled
permutation turns its control into a hub.** Every wire from the data to the output is routed through
the site that holds the permutation, and what the two ends still share directly is only the letter
counts of the word.

The manuscript copies the permutation over a whole region, and there the same law holds in a sharper
form: **the wire must touch the hull of the controller**. We prove this law for the classical
prices, meaning the upper quantum functionals of non-crossing families of cuts, which live on trees. The manuscript proves it for its Euclidean price, which lives in the
plane, when the controller lies on and below a line and the data and the output lie above its part on
the line; its reflection formula is that case. **Taking the manuscript's results as given, we prove
the law in the plane for every finite controller and every pair of points** (Theorem 3).

Every number below is reproduced by a script in `scripts/`. A write-up with complete proofs is in
[paper/main.pdf](paper/main.pdf).

## The theorem

A word $`Y\in[q]^n`$ is copied on a finite set $`A`$ of sites, a permutation $`\pi\in S_n`$ is held at
one site $`S`$, and the permuted word $`\pi Y`$ is copied on a finite set $`B`$ of sites:

```math
T_n(A;S;B)=\sum_{\pi\in S_n}\ \sum_{Y\in[q]^n} e_Y^{\otimes A}\otimes e_\pi\otimes e_{\pi Y}^{\otimes B}.
```

With one data site $`K`$ and one output site $`V`$ this is
$`T_n=\sum_{\pi,Y}e_Y\otimes e_\pi\otimes e_{\pi Y}`$. A site may belong to both $`A`$ and $`B`$, and
$`S`$ may be one of them.

A *spectral point* $`F`$ (Strassen) is monotone under local linear maps, multiplicative on tensor
products and additive on direct sums. A label of dimension $`D`$ copied on a set $`X`$ of sites, a
*diagonal*, has $`F=D^{W(X)}`$; the exponent $`W(X)`$ is the *width* of $`X`$ as seen by $`F`$. On two
sites the diagonal is a *wire* and its width is the *distance* $`d(i,j)`$ between them. OpenAI's
manuscripts call $`\log F`$, suitably scaled, a *price*. Below $`A\cup S`$ means $`A`$ with the site
$`S`$ added.

**Theorem 1 (every field, every spectral point).** Over any field, for any $`q\ge 2`$, any finite sets
$`A,B`$ and any spectral point $`F`$,

```math
\big(W(A\cup S)+W(B\cup S)\big)\log d_n\ \le\ \log F\big(T_n(A;S;B)\big)\ \le\ \big(W(A\cup S)+W(B\cup S)\big)\,n\log q ,
```

where $`d_n\ge q^n/(n+1)^{(q-1)(q+2)/2}`$ is the largest dimension of a Specht module with at most
$`q`$ rows. The two sides differ by $`O(\log n)`$. For single sites,

```math
\log F(T_n)=\big(d(S,K)+d(S,V)\big)\,n\log q-O(\log n).
```

**Proposition (exact formula in characteristic zero).** For single sites, in characteristic zero or
larger than $`n`$,

```math
F(T_n)=\sum_{\lambda\vdash n,\ \le q\ \mathrm{rows}} d_\lambda^{\,d(S,K)+d(S,V)}\ m_\lambda^{\,d(K,V)} ,
```

where $`d_\lambda`$ is the number of standard tableaux of shape $`\lambda`$ and $`m_\lambda`$ the number
of semistandard ones with entries in $`[q]`$.

**Theorem 2 (tree prices, any controller).** Over the complex numbers, let $`F`$ be a quantum
functional of Christandl, Vrana and Zuiddam, with weights on a non-crossing family of cuts of the
sites. Such an $`F`$ is realized by a tree: the sites are vertices, the cuts are the edges and the
weights their lengths, and the width of a set of sites is the length of the subtree it spans. Let
every site hold any of the three labels $`Y`$, $`\pi`$, $`\pi Y`$, each label being held somewhere, and
call *controller* the set $`C`$ of sites that hold the permutation. Then

```math
\log F(T_n)=W(C)\,\log n!\;+\;W_{\bowtie}\;n\log q\;-\;O(\log n),
```

where $`W_{\bowtie}`$ is the length spanned by the data sites on one copy of the tree and the output
sites on a second copy, the two copies being glued along the hull of the controller, that is the
subtree spanned by $`C`$. For one data site $`K`$ and one output site $`V`$,

```math
W_{\bowtie}=\min_{h\,\in\,\mathrm{hull}(C)}\big(d(K,h)+d(h,V)\big).
```

**Theorem 3 (the Euclidean plane, any controller; conditional on OpenAI's manuscript).** Let $`J`$ be
the Euclidean price of the manuscript over $`\mathbb{F}_q`$. Copy the permutation on a finite set
$`S`$ of points of the plane, of positive diameter and with convex hull $`H`$; put a word of $`n`$
letters over an alphabet of $`D`$ letters at a point $`K`$ and the permuted word at a point $`V`$.
Then

```math
J(T_n)=W(S)\,\log n!\;+\;\min_{h\in H}\big(|K-h|+|h-V|\big)\;n\log D\;+\;o(n).
```

Here $`K`$ and $`V`$ are arbitrary. The manuscript proves this when $`S`$ lies on and below a line and
$`K`$, $`V`$ lie above the part of $`S`$ on the line.

**The law.** Theorems 1, 2 and 3 are three cases of one principle. *The price of a hidden permutation is
the length of the shortest path from the data to the output that touches the hull of its controller,
measured in the space that realizes the price.* Theorem 1 is the case of a one-point
controller in any space. Theorem 2 is the case of a tree with any controller; there, with shared
words, the price is the width of the data and the output in two copies of the tree glued along the
hull. Theorem 3 is the case of the Euclidean plane with any controller, given the manuscript, whose
reflection formula is the case of a controller on and below a line.

In words: the price of the permuted copy is the length of the **detour through the control**. A direct
wire from $`K`$ to $`V`$ would cost $`d(K,V)\,n\log q`$; hiding the permutation at $`S`$ replaces it by
two wires, $`K`$ to $`S`$ and $`S`$ to $`V`$. With shared words the two wires become two diagonals, one
on the data sites and the control, one on the output sites and the control.

## Proofs

**Theorem 1, upper bound.** Take a diagonal of dimension $`q^n`$ on $`A\cup S`$ and another on
$`B\cup S`$. The site $`S`$ then holds a pair of words $`(Y,Z)`$. Applying there the linear map
$`e_Y\otimes e_Z\mapsto\sum_{\pi:\,\pi Y=Z}e_\pi`$ gives $`T_n(A;S;B)`$.

**Theorem 1, lower bound.** Fix a partition $`\lambda`$ of $`n`$ with at most $`q`$ rows and let
$`T_1,\dots,T_d`$ be the standard tableaux of shape $`\lambda`$, so $`d=d_\lambda`$. Let $`Y_i`$ be the word
whose letter at position $`x`$ is the row of $`x`$ in $`T_i`$.

*Lemma.* Over every field the $`d^2`$ vectors $`w_{ij}=\sum_{\pi:\,\pi Y_i=Y_j}e_\pi`$ are linearly
independent.

Given the lemma, project one site of $`A`$ onto the words $`Y_i`$ and one site of $`B`$ onto the words
$`Y_j`$. The tensor becomes $`\sum_{i,j}e_{Y_i}^{\otimes A}\otimes w_{ij}\otimes e_{Y_j}^{\otimes B}`$. A linear
map at $`S`$ sending $`w_{ij}`$ to $`e_i\otimes e_j`$ turns it into the product of a diagonal of dimension
$`d`$ on $`A\cup S`$ and one on $`B\cup S`$. Take $`\lambda`$ with $`d_\lambda`$ largest. The estimate for
$`d_n`$ follows from $`\sum_\lambda d_\lambda m_\lambda=q^n`$, a sum of at most $`(n+1)^{q-1}`$ terms with
$`m_\lambda\le(n+1)^{q(q-1)/2}`$.

*Proof of the lemma.* For standard tableaux $`U,U'`$ let $`\pi_{UU'}`$ be the permutation carrying
$`U`$ to $`U'`$ entry by entry, and $`C_U`$ the column group of $`U`$. For a function $`f`$ on $`S_n`$ put

```math
\Phi_{UU'}(f)=\sum_{\sigma\in C_U}\mathrm{sgn}(\sigma)\,f\big(\pi_{UU'}\,\sigma^{-1}\big).
```

Read $`w_{ij}`$ as the function $`\pi\mapsto[\pi Y_i=Y_j]`$. A direct computation with polytabloids gives
$`\Phi_{UU'}(w_{ij})=c_{Ui}\,c_{U'j}`$, where $`c_{Ui}`$ is the coefficient of the tabloid of $`T_i`$ in the
polytabloid of $`U`$. The matrix $`(c_{Ui})`$ is unitriangular for the dominance order; this is the
classical proof that standard polytabloids are independent over every field (James). So the matrix
of the numbers $`\Phi_{UU'}(w_{ij})`$ has determinant $`\pm1`$ over the integers, and the $`w_{ij}`$ are
independent over every field.

Both restrictions have integer coefficients. No semisimplicity is used, which is why the
characteristic does not matter.

**The exact formula.** For single sites, $`T_n`$ is the structure tensor of the action of the group algebra of
$`S_n`$ on $`(k^q)^{\otimes n}`$. By Wedderburn's theorem and Schur–Weyl duality it is, up to invertible
maps on each leg and a zero part,

```math
T_n\ \cong\ \bigoplus_{\lambda\vdash n,\ \le q\ \mathrm{rows}}\langle d_\lambda,d_\lambda,m_\lambda\rangle ,
```

a direct sum of matrix multiplication tensors: $`d_\lambda`$ is the dimension of the Specht module,
$`m_\lambda`$ that of the $`GL_q`$-module, and the control leg carries the $`d_\lambda\times d_\lambda`$
matrices. A matrix multiplication tensor is a product of three wires, so

```math
F(T_n)=\sum_\lambda d_\lambda^{\,d(S,K)+d(S,V)}\ m_\lambda^{\,d(K,V)} .
```

The same proof works in characteristic larger than $`n`$.

**Theorem 2.** Two facts about $`F`$ reduce the statement to one cut at a time. First, $`F`$ is at most
the product over the cuts of the flattening ranks raised to the weights; Vrana and Zuiddam prove that
$`F`$ is the largest spectral point below this product. Second, $`\log F`$ is at least the weighted sum
of the entropies of the normalized tensor across the cuts; this follows from the definition of $`F`$
through isotypic projections, because the Schur–Weyl measure of a state concentrates on its spectrum.
Across one cut:

- If both sides hold the permutation, the rank is $`n!`$ when all the words are on one side and
  $`n!\,q^n`$ otherwise, and the spectrum is flat.
- If one side holds no permutation, it holds no word, one word or both. The rank is $`1`$ or $`q^n`$
  with a flat spectrum, or, with both words, the number of pairs of words of equal type when the other
  side holds a word, and $`\sum_\lambda d_\lambda^2`$ when it holds only the permutation. In these two
  cases the entropies are $`n\log q+\mathbb{E}\,\log N_{\mathrm{type}}`$ and
  $`H(p)+2\,\mathbb{E}_p\log d_\lambda`$. Ranks and entropies are all $`2n\log q-O(\log n)`$.

So an edge of the tree contributes $`\log n!`$ exactly when it lies in the hull of the controller. An
edge of the hull contributes $`n\log q`$ when there are words on both of its sides. An edge outside the
hull contributes $`n\log q`$ for each of the two words held on its side away from the controller. This
is the count of the edges spanned by the data on one copy of the tree and the output on the other,
when the two copies are glued along the hull.

**Theorem 3.** Two statements of the manuscript are used. The first is its lemma "Reveal": copying a
label to further points raises the price by at most the increase of the width times the logarithm of
the dimension. Applied to the permutation, it says that the normalized price for a controller $`S`$
is at least the normalized price for any larger controller. The second is its reflection formula:
for a controller on and below a line, and $`K`$, $`V`$ above the part of the controller on the line,
the normalized price per lane is the distance from $`K`$ to the mirror image of $`V`$.

The upper bound is the path itself: a point $`h`$ of the hull holds the permutation at no cost, so
the tensor is contained in two wires through $`h`$. For the lower bound let $`h`$ be the best point of
the hull, and suppose it is not on the segment from $`K`$ to $`V`$ (otherwise the direct wire gives
the bound). The ellipse with foci $`K`$ and $`V`$ through $`h`$ has a tangent line $`\ell`$ at $`h`$.
Because $`h`$ is the best point of a convex set, the whole hull lies on the side of $`\ell`$ away from
the ellipse. Add to the controller two far points of $`\ell`$, one on each side of $`h`$. The larger
controller lies on and below $`\ell`$, and $`K`$, $`V`$ lie above its part on $`\ell`$, so the
manuscript's formula applies to it and gives the distance from $`K`$ to the mirror image of $`V`$ in
$`\ell`$. By the reflection property of the ellipse this distance is $`|K-h|+|h-V|`$. Since the
price for the original controller is at least the price for the larger one, the lower bound follows.

*What exactly is assumed.* The tangent line has an arbitrary direction, while the manuscript states
its formula for the horizontal axis, and its price is not known to take equal values on rotated
placements. What we use is that the manuscript's proofs in the section on reflection rely only on the
defining properties of its price (additivity, monotonicity under local maps, homogeneity, the rule for
direct sums, the bound for moving an index), and that these properties are preserved by rotations. So
Theorem 3 is conditional on those statements holding for every price with these properties, which is
how we read the manuscript's proofs.

**Positive characteristic and simple modules.** In characteristic $`p\le n`$ the group algebra is not
semisimple and the exact decomposition is not available; Theorem 1 does not need it. A second
route gives the same leading term and shows what the simple modules do.

- Let $`D`$ be a simple constituent of dimension $`m`$ of the $`S_n`$-module $`(k^q)^{\otimes n}`$. It is
  absolutely simple, so the group algebra maps onto all $`m\times m`$ matrices acting on $`D`$, and
  $`T_n`$ restricts to $`\langle m,m,1\rangle`$: two wires of dimension $`m`$ through $`S`$.
- Coulembier, Ostrik and Tubbenhauer prove that the number $`b_n`$ of indecomposable summands of
  $`V^{\otimes n}`$ satisfies $`b_n^{1/n}\to\dim V`$ for $`GL_q`$ over any field, and that here $`b_n`$ is
  the sum of the dimensions of the simple modules $`D_\lambda`$ with at most $`q`$ rows. There are at
  most $`(n+1)^q`$ of them, so the largest simple constituent also has dimension $`q^{\,n-o(n)}`$.
- Alman, Li and Pratt prove that the edge support functionals are spectral points over every field.
  So over every field there are explicit spectral points with both distances positive.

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
  its ends. Two large pairs anchored at $`S`$ and a negligible pair from $`K`$ to $`V`$ give the detour
  formula.
- **The process is reversible for whoever holds the control.** Undoing the controlled permutation needs
  $`S`$; without it the data and the output are decoupled. This is the mechanism of a private channel
  with permutations as keys.

**Positive characteristic.** There are no states over a finite field, but Theorem 1 says the routing
survives: the two links through the hub are extracted by maps with integer coefficients, at the rate
of the Specht modules. The rate at which the simple modules extract matrix multiplication is the
growth rate of the number of indecomposable summands of tensor powers, a theorem on tensor categories
in positive characteristic.

**An observation.** For the binary alphabet in characteristic 2 the constituents attached to the tilting
module $`T(2^k-1)`$ grow at rate $`2\cos(\pi/2^{k+1})`$: 1.4142, 1.8478, 1.9616, 1.9904 for $`k=1,2,3,4`$,
matched to four decimals. These numbers are quantum dimensions of the two-dimensional representation of
quantum $`SL_2`$ at roots of unity, in line with the higher Verlinde categories of Benson, Etingof and
Ostrik, which are built from the same tilting modules. Sector by sector, the routing rates of the hub
look like quantum dimensions.

## Where this sits in the proof of the extended Riemann hypothesis

**The tensor.** In the manuscript's section "Reflection by a controlled permutation" the *twist* of a
wire is exactly $`T_n`$, with the permutation copied on a set of points, the controller. The twist of a
diagonal is the tensor with shared words. The lemma "Wire witness" gives the value of the twisted wire,
and the reflection formula for diagonals is deduced from that lemma by geometry.

**The law in three worlds.**

| Price | Space that realizes it | Controller | Proved by |
| --- | --- | --- | --- |
| Any spectral point over any field | any | one point | Theorem 1 |
| Upper quantum functionals of non-crossing families of cuts, over the complex numbers | a tree | any set of sites | Theorem 2 |
| The Euclidean price of the manuscript over $`\mathbb{F}_q`$ | the plane | on and below a line, with data and output above its part on the line | the manuscript: "Wire witness" and the corollary on reflected diagonals |
| The same price | the plane | any finite set of points | Theorem 3, given the manuscript |

In each row the price of the permuted copy is the shortest path from the data to the output through
the hull of the controller. In the plane, with the controller on a line, that path is the distance to
the mirror image, by the reflection principle. This is the manuscript's formula.

**One-point controller.** When the permutation is held at a single point $`O`$, Theorem 1 gives the
value of every twisted diagonal for every spectral point over every field, in particular for the
manuscript's price. Per lane it is

```math
\big(W(A\cup O)+W(B\cup O)\big)\log q .
```

In the manuscript's picture these are two *pages*, two copies of the plane, glued at the single point
$`O`$: every path from one page to the other passes through the hub.

- A wire between the two copies of $`a=(0,1)`$: $`2\log q`$, the value of "Wire witness".
- Data and controller at the origin, output at $`V=(-1,1)`$: $`\sqrt2\,\log q`$.
- Data at the origin and at $`V`$, permuted copy added at $`V`$: the increment is again $`\sqrt2\,\log q`$.
  With the controller extended along the horizontal axis the manuscript's value is $`\log q`$, the
  distance from $`V`$ to the axis.

**The same distances in two spaces.** Put the controller at $`(-T,0)`$ and $`(T,0)`$ and both ends of
the wire at $`a=(0,1)`$. The three distances are $`2T`$, $`\sqrt{T^2+1}`$ and $`\sqrt{T^2+1}`$. They fit
in the plane. They also fit in a tripod, three legs of lengths $`T`$, $`T`$ and $`\sqrt{T^2+1}-T`$
meeting at a point, which is the tree of the classical price with these distances. In the plane the
hull of the controller is a segment, at distance 1 from $`a`$. In the tripod it is the path through
the centre, at distance $`\sqrt{T^2+1}-T`$ from $`a`$.

| $`T`$ | Tripod: distance to the hull | Classical value | Plane: distance to the hull | Euclidean value |
| --- | --- | --- | --- | --- |
| 0.5 | 0.62 | 1.24 | 1 | 2 |
| 1 | 0.41 | 0.83 | 1 | 2 |
| 3 | 0.16 | 0.32 | 1 | 2 |
| 10 | 0.05 | 0.10 | 1 | 2 |

Values are per lane, in units of $`\log q`$, after the price $`W(C)\log n!`$ of the controller. The
classical values are Theorem 2; the Euclidean ones are the manuscript's, over $`\mathbb{F}_q`$. So a classical price and the
Euclidean price that agree on every wire and every shared label among these three sites give the
hidden permutation different values, and the law says which: twice the distance from the ends to the
hull.

Zhou observed that a Euclidean spectral point and a quantum functional with the same set weights can
differ on general tensors. The hidden permutation is an explicit family where they do, with a formula
on both sides. It is also a class of tensors whose value per lane is determined, up to $`O((\log n)/n)`$,
at every classical spectral point, which bears on the question he raises about structural classes with
exact formulas.

**How the cases are proved.** For a one-point controller, by two explicit restrictions. On
trees, by flattening ranks and entropies, one cut at a time. In the plane with the controller on and
below a line, by the manuscript's argument, which uses the geometry of its price through the lemma
"Controlled vectors": wires exhibited inside the tensor certify at most the tripod value, and the rest
comes from the Euclidean price itself. In the plane with any controller, by comparing the controller
with a larger one along a tangent line, as described above for Theorem 3.

**The plane, any controller.** Given the manuscript, the price of a wire from $`K`$ to $`V`$ is the
shortest path through the hull $`H`$ of the controller, for every finite controller and every pair of
points. Example: controller on $`[0,1]\times\{0\}`$, $`K=(-1,1)`$, $`V=(1,4)`$. The shortest path
through the hull passes through $`(0,0)`$ and has length $`\sqrt2+\sqrt{17}\approx5.537`$, and this is
the value. The nearest points of the hull give only $`4+\sqrt2\approx5.414`$ and the mirror image in
the line of the controller only $`\sqrt{29}\approx5.385`$; the right mirror is the tangent line to the
ellipse at $`(0,0)`$. An earlier version of this page listed this example as open.

Three further statements follow from the same comparison; details are in the paper.

- *Hidden matrices.* Among all families of $`d\times d`$ matrices between $`K`$ and $`V`$ selected by
  a label copied on the controller, the normalized price per unit of $`\log d`$ is at most the
  shortest path through the hull, and hidden permutations of lanes approach it.
- *Shared words without the strip.* The manuscript's reflection formula for a word shared on a set
  $`A`$ and a permuted word shared on a set $`B`$ holds for every line with the controller on one
  side and $`A`$, $`B`$ on the other, whenever the hull of $`A`$ and of the mirror image of $`B`$
  meets the line inside $`H`$.
- *The mirror bound.* The lower bound of the manuscript's theorem "Mirror bound" holds for every
  finite controller in the closed lower half-plane. The hypothesis that the controller reaches
  beyond $`\pm T`$ and beyond the holding set along the axis is not needed.

A direct construction, which does not use the manuscript's unfolding of the two pages, covers the case
in which $`K`$ and $`V`$ have the same nearest point on the hull: running the proof of "Wire witness"
with two families of vectors instead of one gives at least the sum of the distances of $`K`$ and $`V`$
to the hull.

All of this depends on our reading of the manuscript and has not been checked by a human expert.

**What is open.** *Shared words in general position.* Example: controller $`\{(0,0),(0,-1)\}`$, word
shared at $`(-1,1)`$ and $`(1,1)`$, permuted word at $`(0,1)`$. The value per lane lies between
$`1+\sqrt5\approx3.236`$ and $`2+\sqrt2\approx3.414`$ and is not known. *Other spaces.* The
conjecture below.

**Conjecture.** The law holds for every spectral point in its complete space of nonpositive curvature;
the manuscripts realize every spectral point in such a space.

**Roadmap.** Decide the value for shared words in general position. Prove or test the conjecture
beyond trees and the plane. Give the same treatment to the other controlled operation of the
manuscript's lower bound, multiplication by a bit. The deduction of Theorem 3 from the statements of
the manuscript is formalized in Lean (`lean/PlanePrinciple.lean`); formalize Theorem 1, whose proof is
elementary.

## Why the control is a hub: non-commutativity

The exact formula in characteristic zero uses nothing special about permutations.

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
| Theorem 1 | proved above | `06_general_case.py`: the lemma in characteristic 0, 2 and 3 for eight shapes up to $`n=6`$; the identity of its proof; the size of $`d_n`$ |
| Exact formula in characteristic zero | standard consequence of Wedderburn and Schur–Weyl | `01_hub_formula.py`: Schur–Weyl bookkeeping; flattening ranks for $`q=2`$, $`n\le5`$ and $`q=3`$, $`n\le4`$ |
| Simple constituents in positive characteristic | Coulembier, Ostrik, Tubbenhauer (cited) | `02_every_characteristic.py`: the binary case in characteristic 2, simple modules computed directly for $`n\le13`$ |
| Entanglement formulas | consequence of the exact formula | `03_entanglement.py`: exact second and third moments of the control, nine cases |
| Rates $`2\cos(\pi/2^{k+1})`$ | numerical observation | `02_every_characteristic.py`, $`k\le4`$ |
| Proposition on group actions | same proof as the exact formula | `04_abelian_control.py`: cyclic shifts |
| Reflection principle and worked values | elementary | `05_reflection.py` |
| Theorem 2 | proved above from the definition of the quantum functionals and a theorem of Vrana and Zuiddam | `07_classical_prices.py`: flattening ranks for random assignments of the labels, 582 cuts covering every case; the tree bookkeeping on 3000 random trees; one entropy by enumeration in small cases, both formulas against the bound |
| Tripod and plane table | elementary | `07_classical_prices.py` |
| Wires inside the tensor certify at most the tripod value | flattening ranks are monotone and multiplicative; Crofton's formula | `06_general_case.py`: flattening ranks of the smallest example over a large prime and over $`\mathbb{F}_q`$ |
| The law in the Euclidean plane, data and output above the controller | OpenAI's manuscript (cited) | — |
| Theorem 3: the law in the plane for every controller and every pair of points | conditional on the manuscript's results; proof in the paper | `lean/PlanePrinciple.lean`: the deduction of Theorem 3 from four hypotheses on the price (the statements taken from the manuscript), checked with Lean 4 and Mathlib; `09_plane_principle.py`: the plane geometry of the proof on 2000 random configurations. Neither checks the manuscript's statements |
| Hidden matrices, shared words without the strip, mirror bound without the extent of the controller | conditional on the manuscript's results; proofs in the paper | `09_plane_principle.py`: the half-perimeter identity and the two examples |
| Direct construction for a common nearest point on the hull | conditional on the manuscript's lemmas; proof in the paper | `08_matching.py`: the matching step in the smallest case |
| The law for every spectral point | conjecture | — |
| Edge support functionals are spectral points over every field | Alman, Li, Pratt | cited |

We searched in good faith, not exhaustively, and did not find Theorems 1 and 2, the law in this form or
the entanglement reading in the literature; the ingredients are standard, and the exact formula in
characteristic zero is a direct consequence of classical facts. That a Euclidean spectral point and a quantum functional
with equal set weights can differ on general tensors is an observation of Zhou. That the known
explicit spectral points give exactly tree metrics on wires is proved in the Hexagon preprint cited
below.

## Reproducing the checks

Python 3.8 or later, no dependencies.

```
python scripts/run_all.py
```

The Lean file `lean/PlanePrinciple.lean` needs Lean 4 (v4.37.0-rc1) and Mathlib; see `lean/README.md`.
It proves Theorem 3 from four hypotheses on the price, packaged as the structure `PlanePrice`; the main
theorems are `PlanePrice.price_eq_shortest_path` and `PlanePrice.price_eq_delta`, and `#print axioms`
reports only `propext`, `Classical.choice` and `Quot.sound`.

For version 4, [`lean/DueQuestioni.lean`](lean/DueQuestioni.lean) adds six conditional checks for
Example 22 and Theorem 23. See the [Lean project](lean/README.md) for the hypotheses, scope and
commands to reproduce the checks.

## Sources

- OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions*,
  [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf);
  the reflection step is its section "Reflection by a controlled permutation", with the lemmas
  "Controlled vectors" and "Wire witness" and the corollary on reflected diagonals.
- G. D. James, *The Representation Theory of the Symmetric Groups*, Lecture Notes in Mathematics 682,
  Springer, 1978: standard polytabloids and the dominance order.
- OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).
- A. Sutherland, [*The extended Riemann hypothesis: verification status*](https://math.mit.edu/~drew/erh).
- J. Alman, B. Li, K. Pratt, [*The edge of the asymptotic spectrum of tensors*](https://arxiv.org/abs/2604.01386).
- K. Coulembier, V. Ostrik, D. Tubbenhauer, [*Growth rates of the number of indecomposable summands in tensor powers*](https://arxiv.org/abs/2301.00885).
- M. Christandl, P. Vrana, J. Zuiddam, [*Universal points in the asymptotic spectrum of tensors*](https://arxiv.org/abs/1709.07851).
- P. Vrana, J. Zuiddam, [*The asymptotic spectrum of tensors is connected*](https://arxiv.org/abs/2611.34664):
  the non-crossing upper quantum functionals are spectral points, each the largest one below the
  weighted product of the flattening ranks.
- H. Zhou, [*Asymptotic spectral geometry and the complexity of tensors*](https://arxiv.org/abs/2611.38525):
  cut mixtures, Euclidean evaluations and open problems.
- [*Known explicit points of the asymptotic spectrum give only tree metrics on wires*](https://hexagonmath.org/2612.01168v1),
  Hexagon preprint 2612.01168 (contributor F. Alderliefste): the known explicit spectral points give
  tree metrics, and the Euclidean ones lie outside their closure.
- D. Benson, P. Etingof, V. Ostrik, [*New incompressible symmetric tensor categories in positive characteristic*](https://arxiv.org/abs/2003.10499).
- Earlier notes on the introductory sketch of the manuscript: [rh-slopes-torsion-notes](https://github.com/giuliohome/rh-slopes-torsion-notes).

## Authorship and license

By the repository owner, written with the assistance of Claude (an AI model by Anthropic).
Code under the MIT license ([LICENSE](LICENSE)); text under CC BY 4.0 ([LICENSE-TEXT.md](LICENSE-TEXT.md)).
A draft of the paper was reviewed with a second model, Kimi K3.1 Pro, whose remarks led to corrections. Section 5 with Theorem 3 was refereed afterwards by a separate instance of Claude (corrections followed) and then by Kimi K3.1 Pro, which reported no error.
Corrections are welcome: please open an issue.
