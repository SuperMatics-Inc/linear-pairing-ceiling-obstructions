# Readable revision record

## Reading order

- The Overview leads with the question, the method-versus-physics distinction, and the weaker ceiling. Table 1 gives the headline results; the detailed tables sit with their respective results in Appendices C through E.
- Sections 3 and 4 retain the three-site witness, the frequency-uniform grand-canonical result and its canonical consequence, with short proof sketches. The text then states the limitations and open problems.
- Appendices A through E contain the model definitions, the torus embedding and fixed-field setup, annealed bounds and reflection tests, determinant examples, strong-coupling bounds, and pure bond-SSH results. Appendix F (`paper/proofs.tex`) collects auxiliary statements, certificates and detailed proofs. The original labels remain available.
- Figure 1 (`paper/figures/route-map.tex`) maps the methods and their limits from `paper/main.tex`. The README image is exported from the same TikZ with `paper/figures/render_readme_figure.py`.
- Figure 2 (`paper/figures/cumulant-ray.tex`) plots the exact lower bound in `eq:witness` from `paper/main.tex`, for $U=t=1$, $\delta=4\tau$, $\tau=C\Omega$, $C\in\{1,2\}$ and $10^{-3}\le\Omega/t\le10^{-1}$. No measurements, fits or regenerated replay numbers enter either figure.

## Statement and proof audit

From the repository root, the command below compares the original source read from `origin/main` (observed at `f0e7205a17636526f075bd0b50d66aad1ab3e080`) with the working source after expanding `paper/proofs.tex`. It compares multisets after folding whitespace and removing label and reference commands; a location prefix changes from `Section` to `Appendix` when a section moves. Display bodies are checked independently. The disclosure/data block is compared as raw bytes.

```sh
python - <<'PY'
from collections import Counter
from difflib import SequenceMatcher, unified_diff
from pathlib import Path
import re
import subprocess

root = Path.cwd()
old = subprocess.check_output(['git', '-C', str(root), 'show', 'origin/main:paper/main.tex'])
main = (root / 'paper/main.tex').read_bytes()
new = main.replace(br'\input{proofs}', (root / 'paper/proofs.tex').read_bytes())


def blocks(source, kinds, locations=False):
    pattern = r'\\begin\{(' + kinds + r')\}.*?\\end\{\1\}'
    found = []
    for match in re.finditer(pattern, source.decode(), re.S):
        text = match[0]
        label = re.search(r'\\label\{([^}]+)\}', text)
        norm = re.sub(r'(?:Section|Appendix)~(?=\\ref\{sec:)', 'Location~', text)
        norm = re.sub(r'\\(?:label|ref|eqref)\{[^}]+\}', '', norm)
        norm = re.sub(r'\s+', ' ', norm).strip()
        found.append((norm, label[1] if label else match[1], text))
    return found if locations else Counter(x[0] for x in found)


groups = [
    ('Core statements', 'theorem|lemma|proposition|definition'),
    ('Corollaries and remarks', 'corollary|remark'),
    ('Proofs', 'proof'),
    ('Numbered displays', 'equation|align|gather|multline'),
]
for title, kinds in groups:
    a, b = blocks(old, kinds), blocks(new, kinds)
    print(f'{title}: {sum((a & b).values())}/{sum(a.values())} unchanged; {sum(b.values())} current.')
    removed = a - b
    added = b - a
    left = [(label, text) for norm, label, text in blocks(old, kinds, True) if removed[norm]]
    right = [(label, text) for norm, label, text in blocks(new, kinds, True) if added[norm]]
    for label, text in left:
        i = max(range(len(right)), key=lambda i: SequenceMatcher(
            None, text.split(), right[i][1].split(), autojunk=False).ratio())
        new_label, new_text = right.pop(i)
        print(label)
        print(''.join(unified_diff(text.splitlines(True), new_text.splitlines(True),
                                   fromfile='origin/main', tofile='readable', n=0)))
labels = lambda s: set(re.findall(br'\\label\{([^}]+)\}', s))
missing = labels(old) - labels(new)
print('Missing original labels:', sorted(missing))
assert not missing
pattern = br'\\section\*\{Acknowledgments and disclosures\}.*?(?=\n\s*\\(?:bibliographystyle|input)\{)'
assert re.search(pattern, old, re.S)[0] == re.search(pattern, main, re.S)[0]
print('Disclosure and data availability: byte-identical.')
needle = b'This preprint has not been peer reviewed.'
old_readme = subprocess.check_output(['git', '-C', str(root), 'show', 'origin/main:README.md'])
readme_line = lambda s: [line for line in s.splitlines(keepends=True) if needle in line]
assert readme_line(old_readme) == readme_line((root / 'README.md').read_bytes()) != []
print('README disclosure line: byte-identical.')
PY
```

Observed summary:

```text
Core statements: 14/20 unchanged; 20 current.
Corollaries and remarks: 11/18 unchanged; 18 current.
Proofs: 16/19 unchanged; 19 current.
Numbered displays: 62/63 unchanged; 63 current.
Missing original labels: []
Disclosure and data availability: byte-identical.
README disclosure line: byte-identical.
```

Changed core statements: `thm:witness`, `thm:rp`, `thm:gc`, `thm:min-rep`, `prop:nonmonotone`, `thm:routes`.
The one changed numbered display is `eq:c4h`; only its signed argument changes.

The table audit checked all 16 manuscript rows and the three README rows
against the corresponding results. The Mott and dilute rows now each name the
nearest-neighbour Hubbard-Holstein-SSH model, the torus domain and the repulsive
parameter range. The Mott half-filling transfer is distinguished from the
dilute transfer at a supporting chemical potential. Other rows now specify
the Holstein witness and annealed models, the uniform and canonical domains,
the reflection and contour settings, and the two-slice history. The annealed
row distinguishes the strict full-ray bound from the separate limsup.
The static dimer, monotonicity and pure bond-SSH rows retain their model and
sector restrictions; the numerical comparisons are not promoted to proofs.

## Statement corrections

The exact old and new text is shown below against `origin/main`, whose
`paper/main.tex` matches the `v1.2.0` tag.

- `thm:witness`: the proof chooses $\delta=4\tau$ to bound the Fermi factor and obtains the coefficient $1/1200$ for that profile. The field definition itself still allows arbitrary positive spacing.
- `rem:nottceil`: the finite-ray bound from `eq:annealed4` is $8348/(675C^2)$; the exponentially small remainder in the sharper estimate vanishes in the limit, giving $248/(675C^2)$ only for the limsup. Both statements are at $\kappa=U/4$, $0\le t\le U/256$, $C\ge\sqrt{252}$ and $\Omega\le U/(64C)$.
- `rem:contour`: the trace comparison supplies an upper bound on a possible trace loss. A perimeter lower bound makes the upper bound grow but cannot give a lower bound on the actual loss.
- `thm:gc`: the convergent source expansion gives a holomorphic logarithm of the normalized partition function and thus a zero-free partition function on the disk. The log density is analytic there, not necessarily nonzero. The real-source estimate is unchanged.
- `thm:min-rep` (iv): at $\beta t=3$, the single-bond activity is at least $(\cosh(3)-1)/4>2$ for all $U_{\rm eff}>0$ as $\beta t^2/U_{\rm eff}\to0$. This defeats the single-bond small-activity estimate for the atomic-gap expansion, not a physical ceiling.
- `prop:nonmonotone`: the certified grand-canonical dimer comparisons depend on the observable and the chemical-potential convention. The canonical calculation evaluates just the off-diagonal correlator on $C_4$, numerically, not the susceptibility; see [the record amendment](records/uniform-ssh/AMENDMENT.md).
- `thm:routes` (ii) and its closing remark: the commutator norm is independent of $g$. The coefficient of $P_b^kX_{b'}$ is $g(-ig/K)^k\operatorname{ad}_{T_b}^k(T_{b'})$, nonzero for adjacent bonds and $g\ne0$. That repeated-bond term suffices; general nested walks need not be nonzero. The thermal momentum scale likewise diverges only for $g\ne0$.
- `thm:rp` and `eq:c4h`: both field arguments are indexed by the first half. The signed one-particle matrix is $h^{C_4}(u,-v)$. Diagonal similarity is to $[K_{\mathrm{direct}}(u,-v)]_{u,v\in S}$, not to the ordinary direct-kernel principal matrix. The field tuple and all four finite certificates are unchanged.
- `rem:rpscope`: the direct result is a dimer failure. The particle-hole failure at $\beta=1,t=2$ lifts only for the stated cut with an induced, reflection-preserved zero-flux $C_4$ and a domain admitting the common exterior pins. The subsection introduction and the open-problems list no longer claim failure on every geometry used for chessboard factorization. Table 2 names the signed matrix.
- `thm:routes` (i), its closing remark and Table 5: the antiadiabatic statement concerns the particular instantaneous operator at $t=\mu=0$, $N=4$ on the separate four-site ring, not all instantaneous two-body operators or the allowed square tori. The two stated sector minima agree; no excitation gap above the full ground eigenspace is calculated. The vacuum limit is justified in the proof.
- `thm:routes` (iii): take the thermodynamic limit through even tori for grand-canonical half filling at $\mu=0$, with $L\ge2m$ for the stated distance. The order of limits and tail in `eq:staircase` are unchanged.

Exact line changes (`-` original, `+` readable):

```diff
thm:witness
--- origin/main
+++ readable
@@ -10 +10 @@
-For every $t,U>0$ and every $0<\Omega\le\tau\le t/4$,
+For every $t,U>0$ and every $0<\Omega\le\tau\le t/4$, with $\delta=4\tau$,

rem:nottceil
--- origin/main
+++ readable
@@ -3,5 +3,5 @@
-Compare \eqref{eq:annealed4} with Theorem~\ref{thm:witness}. At a fixed static field
-the first cumulant is $\Theta(\Omega^2/\tau^3)$ and diverges along any linear ray;
-under the annealed measure it is at most a constant times $\Omega^2/\tau^2$, and
-$248/(675C^2)$ is a genuine constant along the ray. This removes the fixed-field
-resonance as an obstruction to the annealed route, and it does not produce a ceiling.
+At the fixed-field witness the first cumulant is $\Theta(\Omega^2/\tau^3)$ and
+diverges along each fixed admissible ray. For the annealed coefficient at
+$\kappa=U/4$, Eq.~\ref{eq:annealed4} gives a finite-ray upper bound of
+$8348/(675C^2)$, while Eq.~\ref{eq:ray} bounds the limsup by $248/(675C^2)$.
+The resonance divergence is absent, but this does not produce a pair-decay ceiling.

rem:contour
--- origin/main
+++ readable
@@ -23,2 +23,2 @@
-charges at least $e^{8\beta t|\partial_{\mathrm{out}}U_0|}$. Any
-contour enclosing an $\ell^1$ ball of radius $M$ in $\mathbb{Z}^2$ has
+allows a loss factor of $e^{8\beta t|\partial_{\mathrm{out}}U_0|}$. Any contour
+enclosing an $\ell^1$ ball of radius $M$ in $\mathbb{Z}^2$ has
@@ -26,6 +26,6 @@
-contributes at least $M+1$ sites. The price is therefore at least exponential in
-$8\beta tM$, which for $\tau\lesssim t$ grows faster in $M$ than any fixed-rate decay
-$e^{-\gamma M}$ the contour argument is meant to establish. The synthesis is that in
-two dimensions the cut price and the uncut determinant zero are dual: cutting the
-boundary moves the difficulty into the boundary norm, and keeping it moves the
-difficulty into the zeros.
+contributes at least $M+1$ sites. The resulting upper bound on the comparison
+factor grows exponentially in $M$; it is not a lower bound on the actual cost.
+For $\tau\lesssim t$, using this estimate against $e^{-\gamma M}$ would need a
+rate $\gamma$ exceeding the perimeter contribution. The synthesis is that cutting
+the boundary introduces this norm-comparison loss, while keeping the boundary
+leaves the determinant zeros to be controlled.

thm:gc
--- origin/main
+++ readable
@@ -20,4 +20,4 @@
-Moreover, for every fixed nonzero $r$, the density
-$p_{\Lambda_L}(\xi)=|\Lambda_L|^{-1}\log Z_{\Lambda_L}(\xi)$ of the
-source-augmented model extends to a zero-free analytic function of $\xi$ on
-$|\xi|<\xi_0$, and for real $\xi\in[0,\xi_0/2]$ obeys
+Moreover, for every fixed nonzero $r$, the partition function $Z_{\Lambda_L}(\xi)$
+of the source-augmented model is zero-free on $|\xi|<\xi_0$. Its log density
+$p_{\Lambda_L}(\xi)=|\Lambda_L|^{-1}\log Z_{\Lambda_L}(\xi)$ extends analytically to
+that disk and for real $\xi\in[0,\xi_0/2]$ obeys

thm:min-rep
--- origin/main
+++ readable
@@ -31,4 +31,4 @@
-\item \emph{Mott-edge obstruction.} At $|\mu|=\Ueff/2$ ($G(\mu)=0$), no uniform
-bound of the form $k_B\Tpair\le\max(C_1 t^2/\Ueff,C_2\Gb)$ can hold across $\mu\in\R$
-at $\Ueff>0$, so the $1024(|t|+\Gb)$ term of Theorems~\ref{thm:gc}, \ref{thm:canon},
-\ref{thm:min-att} and~\ref{thm:min-rep} cannot be dropped $\mu$-uniformly.
+\item \emph{Mott-edge obstruction.} At $|\mu|=\Ueff/2$ ($G(\mu)=0$), the
+single-bond activity of the atomic-gap expansion does not stay small at the
+scale $t^2/\Ueff$ uniformly in $\mu\in\R$. This expansion does not justify
+dropping the $1024(|t|+\Gb)$ term $\mu$-uniformly.

prop:nonmonotone
--- origin/main
+++ readable
@@ -6,2 +6,3 @@
-$(t,g,\beta,\mu)$ or at fixed canonical particle number $N$. Specifically, on the
-two-site Hubbard dimer ($t=1$, $g=g_0=0$):
+$(t,g,\beta,\mu)$. Parts (i) and (ii) use the two-site Hubbard dimer ($t=1$,
+$g=g_0=0$). Part (iii) gives a numerical canonical comparison for the
+off-diagonal correlator alone:

thm:rp
--- origin/main
+++ readable
@@ -7 +7 @@
-$t=2$ and $b\in\{1,-1\}$ the principal minor is enclosed in
+$t=2$ the principal minor on $\{-1,1\}$ is enclosed in
@@ -26,3 +26,2 @@
-$\beta=1$ and $t=2$, write $u=(u_1,u_2)$ for the field on the sites $0,1$ and
-$v=(v_1,v_2)$ for the field on the sites $2,3$ before the reflection, so that the
-one-particle matrix is
+$\beta=1$ and $t=2$, index $u=(u_1,u_2)$ and $v=(v_1,v_2)$ by the sites $0,1$
+in the first half. The signed one-particle matrix is
@@ -30 +29 @@
-h^{C_4}(u,v)=\begin{pmatrix}u_1&-t&0&-t\\-t&u_2&-t&0\\0&-t&-v_2&-t\\-t&0&-t&-v_1\end{pmatrix},
+h^{C_4}(u,-v)=\begin{pmatrix}u_1&-t&0&-t\\-t&u_2&-t&0\\0&-t&-v_2&-t\\-t&0&-t&-v_1\end{pmatrix},
@@ -33,2 +32 @@
-which is the field $u\oplus(-v\circ\vartheta)$ of the dimer convention with the
-negative sign acting on the reflected half. At $\beta=1$, $t=2$ and on the
+with the negative sign on the reflected half. At $\beta=1$, $t=2$ and on the
@@ -45,6 +43,6 @@
-The same minor is attained by the direct kernel evaluated at \eqref{eq:c4h}: because
-$\det(e^{\beta h/2}+e^{-\beta h/2})=e^{\beta\Tr h/2}\det(I+e^{-\beta h})$ for the same
-$h$, one has $M_2(u,v)=e^{\beta(u_1+u_2-v_1-v_2)}K_{\mathrm{direct}}(u,v)$ on the pair
-$(u,v)$. The two $3\times3$ matrices on $S\times S$ are therefore diagonally similar,
-by $D(u)=e^{\beta(u_1+u_2)}$ on the left and $D(v)^{-1}$ on the right, and they have
-the same principal minor.
+For the same signed matrix $h=h^{C_4}(u,-v)$,
+$\det(e^{\beta h/2}+e^{-\beta h/2})=e^{\beta\Tr h/2}\det(I+e^{-\beta h})$.
+With $D(u)=e^{\beta(u_1+u_2)}$, this gives
+$M_2^{C_4}(u,v)=D(u)K_{\mathrm{direct}}(u,-v)D(v)^{-1}$.
+Thus $[M_2^{C_4}(u,v)]_{u,v\in S}$ and $[K_{\mathrm{direct}}(u,-v)]_{u,v\in S}$
+are diagonally similar and have the same determinant.

eq:c4h
--- origin/main
+++ readable
@@ -2 +2 @@
-h^{C_4}(u,v)=\begin{pmatrix}u_1&-t&0&-t\\-t&u_2&-t&0\\0&-t&-v_2&-t\\-t&0&-t&-v_1\end{pmatrix},
+h^{C_4}(u,-v)=\begin{pmatrix}u_1&-t&0&-t\\-t&u_2&-t&0\\0&-t&-v_2&-t\\-t&0&-t&-v_1\end{pmatrix},

rem:rpscope
--- origin/main
+++ readable
@@ -3,9 +3,8 @@
-Part (ii) shows that the particle-hole kernel is reflection positive on a dimer, so
-the obstruction of part (iii) is a property of cycles and not of the particle-hole
-transformation itself. Parts (i) and (iii) show that neither the direct kernel nor
-either particle-hole kernel is reflection positive on the geometries for which a
-two-dimensional chessboard factorization would be used, so any reflection positivity
-argument in this problem needs a kernel other than the three written above, together
-with its own proof. No statement here is about the possibility of some other
-factorization. Part (i) fails on a single bond, so the direct-kernel obstruction needs
-no cycle at all; only the particle-hole obstruction of part (iii) is a cycle effect.
+The particle-hole kernels are positive on a dimer. At $\beta=1$ and $t=2$,
+their negative minors persist on a bipartite square torus if the cut contains an
+induced zero-flux $C_4$ preserved by the reflection with the same two cut bonds as
+in part (iii). This uses unrestricted real half-fields so that the same exterior
+pinning is allowed in both arguments. It says nothing about longer chordless rings,
+arbitrary cuts, other reflections or restricted field domains. At $t=0$ the kernels
+factor into products of a function of $u$ and the same function of $v$.
+The direct-kernel obstruction in part (i) needs only a dimer.

thm:routes
--- origin/main
+++ readable
@@ -5,7 +5,7 @@
-\item \emph{No phonon-induced instantaneous atomic gap.} Complete the square in each
-bond oscillator at $t=0$, $\mu=0$:
-$H_{\mathrm{ph},b}+gX_bT_b=\frac{P_b^2}{2M}+\frac{K}{2}(X_b+\frac{g}{K}T_b)^2
--\frac{g^2}{2K}T_b^2$, so the antiadiabatic limit is
-$H^{\mathrm{inst}}_{\mathrm{eff}}=-\frac{g^2}{2K}\sum_bT_b^2$ exactly. On the
-four-site ring $C_4$ at half filling $N=4$ this operator conserves
-$(N_\uparrow,N_\downarrow)$ and every local parity $(-1)^{n_x}$, hence $N_{\mathrm{odd}}$.
+\item \emph{Equal sector minima on the four-site ring.} At $t=\mu=0$, the
+antiadiabatic limit $\Omega\to\infty$ at fixed $g,K$ gives
+$H^{\mathrm{inst}}_{\mathrm{eff}}=-\frac{g^2}{2K}\sum_bT_b^2$ after subtracting the
+phonon zero-point energy.
+On the four-site ring $C_4$ at half filling $N=4$ this operator conserves
+$(N_\uparrow,N_\downarrow)$ and every local parity $(-1)^{n_x}$, hence the count
+$N_{\mathrm{odd}}$ of singly occupied sites.
@@ -14 +14 @@
-$\max\spec(\Sigma_4|_{N_{\mathrm{odd}}>0})=12$ as well, so
+$\max\spec(\Sigma_4|_{N_{\mathrm{odd}}>0})=12$ as well. Consequently
@@ -16,5 +16,5 @@
-\min\spec(H^{\mathrm{inst}}_{\mathrm{eff}})_{N_{\mathrm{odd}}>0}=-6g^2/K$ and the
-phonon-induced gap
-$\Delta_{\mathrm{eff}}=0$.
-\item \emph{Non-terminating bond Lang-Firsov expansion.} For bonds
-$b=\{x,y\}$, $b'=\{y,z\}$ sharing the vertex $y$,
+\min\spec(H^{\mathrm{inst}}_{\mathrm{eff}})_{N_{\mathrm{odd}}>0}=-6g^2/K$, so the
+difference $\Delta_{\mathrm{eff}}$ of the two sector minima is zero.
+\item \emph{Non-terminating bond Lang-Firsov expansion.} Write
+$V_t=-t\sum_bT_b$ and $V_g=g\sum_bX_bT_b$ as in \eqref{eq:Hssh}.
+For distinct bonds $b=\{x,y\}$, $b'=\{y,z\}$ sharing the vertex $y$,
@@ -28,4 +28,3 @@
-$\operatorname{ad}_S^k(H_\Lambda)$ contains degree-$k$ momentum products
-$(g/K)^kP_{b_1}\cdots P_{b_k}\operatorname{ad}_{T_{b_1}}\cdots
-\operatorname{ad}_{T_{b_{k-1}}}(T_{b_k})$ along contiguous bond walks for every
-$k\ge2$, whose thermal root-mean-square scale per factor is
+$\operatorname{ad}_S^k(H_\Lambda)$ contains a nonzero term proportional to
+$P_b^k X_{b'}\operatorname{ad}_{T_b}^k(T_{b'})$ for every $k\ge2$ when $g\ne0$.
+The thermal root-mean-square scale per momentum factor is
@@ -34 +33 @@
-at fixed $\beta,t,g,K$. At first order,
+at fixed $\beta,t,g,K$ with $g\ne0$. At first order,
@@ -38,3 +37,4 @@
-$\mu=0$, $t>0$ and half filling, $\langle\Delta_0^\dagger\Delta_r\rangle=G(r)^2$ with
-$G$ the free-fermion correlator. Along the staircase ray $r_m=(m,m-1)$ of graph
-distance $d_m=2m-1$,
+$\mu=0$ and $t>0$ on even square tori, the grand-canonical state is at half filling
+and $\langle\Delta_0^\dagger\Delta_r\rangle=G(r)^2$ with $G$ the free-fermion
+correlator. Along the staircase ray $r_m=(m,m-1)$, $m\ge1$, the torus distance is
+$d_m=2m-1$ once $L\ge2m$. Taking $L\to\infty$ through even sides gives
@@ -48 +48,2 @@
-Hence for every $A>0$ and $q\in(0,1)$ there are $m$, $\beta t$ and $L\ge4$ with
+Hence for every $A>0$ and $q\in(0,1)$ there are $m$, $\beta t$ and an even
+$L\ge\max(4,2m)$ with

remark
--- origin/main
+++ readable
@@ -2,6 +2,7 @@
-Item (i) says that the antiadiabatic bond model has no instantaneous two-body operator
-separating paired from unpaired sectors on the smallest allowed torus, so an argument
-that first takes $\Omega\to\infty$ and then uses an atomic gap cannot be correct.
-Item (ii) says that a bond Lang-Firsov transformation is not a finite-order device for
-Peierls coupling, in contrast with the site coupling of \eqref{eq:H} where the
-transformation acts diagonally. Item (iii) is a statement about what a condition on
+In item (i), the instantaneous operator $-\frac{g^2}{2K}\sum_bT_b^2$ at $t=\mu=0$
+and $N=4$ has equal minima in $N_{\mathrm{odd}}=0$ and $N_{\mathrm{odd}}>0$.
+The four-site ring is a separate fixture, not a square torus of side $L\ge4$.
+The equality concerns these sector minima, not the excitation gap above the ground
+eigenspace or other instantaneous operators.
+Item (ii) says that at $g\ne0$ a bond Lang-Firsov transformation is not a finite-order
+device for Peierls coupling, in contrast with the site coupling of \eqref{eq:H} where the transformation acts diagonally. Item (iii) is a statement about what a condition on
```

## Scope, restatements and notation

The static-reference remark and `rem:class` use explicit pointers after the auxiliary lemma and witness move. The old informal description of the witness profile adds no hypothesis. The corridor restatement separates proved inequalities from the heuristic comparison of overlapping parameter regimes; bounding the first coefficient does not produce pair decay. A separate remark after the surviving ceiling changes `Section~\ref{sec:survives}` to `Appendix~\ref{sec:survives}`, which the audit normalizes. The local symbols used in the results table are defined before use; the monodromy $U$ in the determinant example is not the Holstein relaxation energy.

```diff
remark
--- origin/main
+++ readable
@@ -2,6 +2,5 @@
-The static reference is therefore not where the difficulty lies: item (iii) gives
-uniform exponential decay of the static pair correlator at every fixed positive
-temperature and for every real field, so any annealed average over static fields
-inherits it. Bounds (i) and (ii) also show that the exact first cumulant is always of
-order at most $U\Omega^2\beta^3/48$; the next theorem shows that this worst-case
-order is attained, at fixed hopping, for a field profile that is not exotic.
+Lemma~\ref{lem:aux}(iii) gives uniform exponential decay of the static pair
+correlator at every fixed positive temperature and for every real field, so any
+annealed average over static fields inherits it. Parts (i) and (ii) also bound
+the exact first cumulant by $U\Omega^2\beta^3/48$; Theorem~\ref{thm:witness} shows
+that this worst-case order is attained at fixed hopping.

rem:class
--- origin/main
+++ readable
@@ -3 +3,2 @@
-The three results above block the following explicitly described class of arguments:
+Theorems~\ref{thm:witness} and~\ref{thm:torus} and Corollary~\ref{cor:scale}
+block the following explicitly described class of arguments:

rem:corridor
--- origin/main
+++ readable
@@ -5,12 +5,11 @@
-The corridor requires $t\le U/256$ and $\tau\le U/64$, so it is the strong-coupling
-corner. In that same corner the frequency-uniform results of
-Section~\ref{sec:survives} and of \cite{stage6} already cover every temperature at or
-above $\min(2^{10}t,\,2^{27}t^2/U)$, which by the proposition is at most $2^{10}t$, a
-fixed multiple of the hopping. Any ceiling proportional to $\Omega$ at fixed $t$ must
-therefore come from the adiabatic window $\tau\ll t$, and inside the corridor the
-frequency at the linear scale is at most $\Omega\le\tau\le U/64$.
-The corridor thus does not reach the window in which a linear ceiling is open unless a
-defect-suppression mechanism is found that does not require a static gap uniform in
-temperature. This paragraph is a synthesis of the arithmetic above with the cited
-ceilings, not an additional theorem, and no statement here excludes the annealed
-route.
+The corridor requires $t\le U/256$ and $\tau\le U/64$, so it is in the strong-coupling
+corner. In that corner the frequency-uniform results of
+Appendix~\ref{sec:survives} and of \cite{stage6} cover temperatures at or
+above $\min(2^{10}t,\,2^{27}t^2/U)$, which by the proposition is at most $2^{10}t$.
+This threshold is independent of $\Omega$ at fixed $t,U$; a ceiling proportional
+to $\Omega$ would need control in the adiabatic window $\tau\ll t$ as well.
+On an admissible ray one has $\Omega\le\tau\le U/64$, so the corridor and the
+frequency-uniform regime need not coincide. What is missing is an estimate that
+promotes the first coefficient to spatial decay there. This is a synthesis of the
+arithmetic with the cited ceilings, not an additional theorem or an exclusion of
+the annealed route.
```

## Proof corrections

The proof of `lem:aux` (ii) uses $r_n\le\Omega^2/\nu_n^2$ to obtain the fourth-power Matsubara sum and the stated frequency-dependent constant; $r_n\le1$ alone is insufficient. The proof of `thm:routes` isolates the highest-momentum monomial, including its $g$-dependent coefficient.

The singlet projector identity in `thm:routes` (i) corrects an error present
in both `origin/main` and the published `v1.2.0` source, not a change introduced
by the readable revision. On the singly occupied spin sector the spin-exchange
operator is $P_{xy}=1/2+2\mathbf S_x\cdot\mathbf S_y$. The old spin expression
gives $-1/4$ on a triplet, whereas $T_b^2/4$ vanishes there. The corrected
identity gives one on the singlet and zero on the triplet. Neither sector
minimum nor the zero-gap conclusion changes.

In `thm:rp` (ii) the two one-particle eigenvalues are $m\pm\rho$; the four energies used in the Gibbs trace are $-m,m,-\rho,\rho$ after centering the one-spin Fock Hamiltonian. The positive-kernel expansion is retained. In (iii) the Arb enclosures certify the finite minors; the independent 80-digit Fock trace is numerical corroboration. Common exterior half-field pins produce opposite physical signs under $h(u,-v)$, and the lift divides each entry by its common positive exterior trace factor before passing to the ring.

In `thm:routes` (i) completing the square is a bondwise identity, not a diagonalization of the noncommuting shifted oscillators. The vacuum Schur complement gives the instantaneous operator in the fixed-$g,K$ limit after subtracting the free zero-point energy. The paired spectrum and the spin-balanced maximum follow from the two classes of ring configurations; the other sector bounds are exact integer checks. In (iii) the analytic Fourier integral gives the ordered-limit tail. The outward-rounded distance-three comparison and finite-cutoff numerical exact diagonalization are not proofs of the limit.

```diff
proof
--- origin/main
+++ readable
@@ -12 +12 @@
-$\sum_{n\ne0}\nu_n^{-4}=\beta^4/720$ together with $r_n\le1$ gives the bound.
+$\sum_{n\ne0}\nu_n^{-4}=\beta^4/720$ together with $r_n\le\Omega^2/\nu_n^2$ gives the bound.

proof
--- origin/main
+++ readable
@@ -18,2 +18,2 @@
-$b=1$, $t=2$ this gives \eqref{eq:dimerfail}, whose endpoints are enclosed by
-outward ball arithmetic and independently by a four-state Fock trace.
+$b=1$, $t=2$ this gives \eqref{eq:dimerfail}, enclosed by outward arithmetic
+and independently checked with a four-state Fock trace.
@@ -21,4 +21,4 @@
-(ii) Replacing $b_2$ by $-b_2$ after the particle-hole transformation on the
-reflected site maps the one-particle spectrum to
-$\{-(b_1-b_2)/2,(b_1-b_2)/2,-\rho,\rho\}$ with
-$\rho=\sqrt{((b_1+b_2)/2)^2+t^2}$, which is \eqref{eq:dimerph}.
+(ii) The one-particle eigenvalues of $h(b_1,-b_2)$ are $m\pm\rho$, with
+$m=(b_1-b_2)/2$ and $\rho=\sqrt{((b_1+b_2)/2)^2+t^2}$. The one-spin Fock energies
+are $0,m-\rho,m+\rho,2m$. Subtracting $m$ gives the centered energies
+$\{-m,m,-\rho,\rho\}$ and the trace \eqref{eq:dimerph}.
@@ -28,5 +28,6 @@
-every $\beta>0$. It becomes positive semidefinite when combined with the leading term of the
-even-sector expansion. With $H_0=\tfrac{b_1+b_2}{2}\sigma_z$ and $V=-t\sigma_x$, the
-Duhamel series for $\Tr_{\mathrm{even}}e^{-\beta(H_0+V)}$ retains only even orders
-because the odd orders carry a single $\sigma_x$ and trace zero. Since $\sigma_x$
-anticommutes with $\sigma_z$, the $2m$-th order is
+every $\beta>0$. After a particle-hole transformation on the second site, this
+term is the odd-parity trace, and the $\pm\rho$ block is even. In a choice of basis
+for the even block, $H_0=\tfrac{b_1+b_2}{2}\sigma_z$ and $V=-t\sigma_x$.
+Odd orders of the Duhamel series for $\Tr_{\mathrm{even}}e^{-\beta(H_0+V)}$ are
+off diagonal and have zero trace. Since $\sigma_x$ anticommutes with $\sigma_z$,
+the $2k$-th order is
@@ -34,2 +35,2 @@
-t^{2m}\int_{0\le u_{2m}\le\dots\le u_1\le\beta}
-2\cosh\Bigl(\alpha(u)\frac{b_1+b_2}{2}\Bigr)\,du_1\dots du_{2m},
+t^{2k}\int_{0\le u_{2k}\le\dots\le u_1\le\beta}
+2\cosh\Bigl(\alpha(u)\frac{b_1+b_2}{2}\Bigr)\,du_1\dots du_{2k},
@@ -37 +38 @@
-\alpha(u)=\beta-2u_1+2u_2-\dots+2u_{2m},
+\alpha(u)=\beta-2u_1+2u_2-\dots+2u_{2k},
@@ -39,7 +40,7 @@
-an integral over the ordered simplex, whose volume is $\beta^{2m}/(2m)!$ and whose
-integrand is already the $2m$-th order term. For every real $\alpha$,
-$2\cosh\bigl(\alpha\tfrac{b_1+b_2}{2}\bigr)
-=2\cosh\bigl(\tfrac{\alpha b_1}{2}\bigr)\cosh\bigl(\tfrac{\alpha b_2}{2}\bigr)
-+2\sinh\bigl(\tfrac{\alpha b_1}{2}\bigr)\sinh\bigl(\tfrac{\alpha b_2}{2}\bigr)$
-is a sum of two rank-one kernels $f(b_1)f(b_2)$, so every $m\ge1$ order is a positive
-combination of such kernels. The $m=0$ order is $2\cosh\bigl(\beta\tfrac{b_1+b_2}{2}\bigr)$,
+over an ordered simplex of volume $\beta^{2k}/(2k)!$. For any real $\alpha$, write
+$a=\alpha b_1/2$ and $b=\alpha b_2/2$. Then
+\[
+2\cosh(a+b)=2\cosh a\cosh b+2\sinh a\sinh b
+\]
+is a sum of two rank-one kernels $f(b_1)f(b_2)$, so every $k\ge1$ order is a positive
+combination of such kernels. The $k=0$ order is $2\cosh\bigl(\beta\tfrac{b_1+b_2}{2}\bigr)$,
@@ -52,3 +53,3 @@
-odd-sector term plus the $m=0$ order is positive semidefinite, adding the $m\ge1$
-orders keeps the even-sector trace positive semidefinite, and \eqref{eq:dimerph} is
-positive semidefinite. The Hadamard square of a positive semidefinite matrix is
+odd-sector term plus the $k=0$ order is positive semidefinite, and adding the
+$k\ge1$ orders keeps the full trace \eqref{eq:dimerph} positive semidefinite.
+The Hadamard square of a positive semidefinite matrix is
@@ -57,16 +58,23 @@
-(iii) Both minors of \eqref{eq:c4fail} are computed in $128$-bit outward ball
-arithmetic from $\exp$ and $\det$ of the four-by-four matrix \eqref{eq:c4h}, and
-independently by diagonalizing that matrix at $80$ decimal digits and summing over the
-sixteen occupation states of the one-spin Fock space; the two enclosures agree to more
-than twenty-five significant digits and both are strictly negative. The reproducing
-identity relating $M_2$ to $K_{\mathrm{direct}}$ on $S\times S$, with the diagonal
-similarity $D(u)=e^{\beta(u_1+u_2)}$ removed, is checked to an absolute error below
-$10^{-12}$. The mechanism is that a
-particle-hole transformation on the reflected half reverses the sign of the hopping on
-the bonds inside each half, which is harmless, and turns the two cut bonds into pairing
-terms whose relative sign is fixed by the zero flux of the four-site loop rather than
-by the canonical $\pi$ flux for which reflection positivity is known. Because the
-minor is a continuous function of the fields and because sending the static fields to
-$+\infty$ on the sites outside an induced four-cycle decouples those sites, the same
-negative minor persists on any larger bipartite ring or square torus containing an
-induced $C_4$.
+(iii) Both minors of \eqref{eq:c4fail} are enclosed in $128$-bit outward ball
+arithmetic using the signed matrix \eqref{eq:c4h}. An independent numerical check
+diagonalizes that matrix at $80$ decimal digits and sums the sixteen centered
+one-spin Fock weights. The replay checks that the determinants of
+$[K_{\mathrm{direct}}(u,-v)]_{u,v\in S}$ and $[M_2^{C_4}(u,v)]_{u,v\in S}$
+differ by less than $10^{-12}$, as required by the exact diagonal similarity.
+
+For the lift in Remark~\ref{rem:rpscope}, embed the same induced zero-flux $C_4$
+across the torus cut, with the reflection exchanging its halves as in part (iii).
+Extend every point of $S$ by $R$ at all exterior half-sites, using the same extended
+set for both indices of the principal matrix. The physical exterior fields in
+$h(u,-v)$ are then $+R$ and $-R$ on the two halves. As $R\to\infty$, the bounded
+eigenvalues converge to those of \eqref{eq:c4h}: eliminating the exterior in the
+Schur complement costs $O(1/R)$. The exterior eigenvalues are those of the two
+blocks $\pm RI+B_\pm$, up to $O(1/R)$ corrections from interblock hopping.
+Let $F_R$ be the product of $2\cosh(\beta\lambda/2)$ over the isolated exterior
+matrix, including both signs of the pin. This factor is positive and independent
+of $u,v$. The ratio of the full exterior contribution to $F_R$ tends to one:
+$\log(2\cosh(\beta\lambda/2))$ has derivative bounded by $\beta/2$, and the
+isolated exterior has the same diverging blocks and the same $O(1/R)$ accuracy.
+Divide the entries of $M_1$ by $F_R$ and those of $M_2$ by $F_R^2$. The normalized
+matrices converge to the two matrices in \eqref{eq:c4fail}, so both minors are
+strictly negative for sufficiently large finite $R$.

proof
--- origin/main
+++ readable
@@ -2 +2,13 @@
-(i) Completing the square is exact, and $T_b^2$ expands as
+(i) The bondwise square identity is
+$H_{\mathrm{ph},b}+gX_bT_b=\frac{P_b^2}{2M}+\frac K2(X_b+\frac gK T_b)^2-\frac{g^2}{2K}T_b^2$.
+The shifted oscillators need not commute. To take the limit, subtract their
+unshifted vacuum energy and write $H=\Omega N_{\mathrm{ph}}+\sqrt{\Omega}W$,
+where $N_{\mathrm{ph}}$ is the total phonon number and
+$W=\frac{g}{\sqrt{2K}}\sum_b(a_b+a_b^\dagger)T_b$. Let $P$ project onto the vacuum
+and $Q=1-P$. On $Q$, $N_{\mathrm{ph}}\ge1$ and
+$N_{\mathrm{ph}}^{-1/2}QWQN_{\mathrm{ph}}^{-1/2}$ is bounded by the oscillator ladder
+bounds. At bounded energy the vacuum Schur complement therefore has limiting
+interaction $-PWQN_{\mathrm{ph}}^{-1}QWP$; $WP$ creates one phonon, and contracting
+its bond index gives $-(g^2/2K)\sum_bT_b^2$.
+
+Now $T_b^2$ expands as
@@ -6,8 +18,15 @@
--n_{z\downarrow})^2$ are conserved. On the paired sector the six hard-core pair states
-give the integer matrix whose exact spectrum is $\{0,4,4,4,8,12\}$ with eigenvector
-$(1,2,1,1,2,1)^{\mathrm T}$ for the value $12$, certified by the integer polynomial
-identity $M(M-4)(M-8)(M-12)=0$. On the fully singly occupied sector
-$\frac14T_b^2=\frac12(1-P_{xy})=\frac14-2\mathbf S_x\cdot\mathbf S_y$, twice a singlet
-projector, and the four-site Heisenberg ring gives the same spectrum on the
-spin-balanced subspace, which is where the value $12$ is attained a second time. On
-the remaining invariant sectors the spectrum of $\Sigma_4$ is computed in exact
+-n_{z\downarrow})^2$ are conserved. In the paired sector the six hard-core pair
+states have diagonal entries $4$ for the four adjacent pairs of occupied sites
+and $8$ for the two opposite pairs. The off-diagonal entries are $2$ between
+these two classes and zero within each class: a single pair hop swaps the class.
+Vectors summing to zero within a class give eigenvalue $4$ three times and $8$
+once. The class-constant block has diagonal entries $4,8$ and off-diagonal entry
+$4\sqrt{2}$ in the normalized class basis, giving eigenvalues $0,12$. The replay
+checks the eigenvalue $12$ and the integer polynomial identity
+$M(M-4I)(M-8I)(M-12I)=0$. On the fully singly occupied sector
+$\frac14T_b^2=\frac12(1-P_{xy})=\frac14-\mathbf S_x\cdot\mathbf S_y$ is the singlet
+projector, where $P_{xy}=\frac12+2\mathbf S_x\cdot\mathbf S_y$ exchanges the two spins.
+In the spin-balanced subspace the resulting matrix has the same diagonal and
+the opposite off-diagonal signs when the up-spin sites label the states.
+Changing the sign of one class gives the paired matrix, so this sector also
+attains $12$. The remaining invariant sectors are checked in exact
@@ -26,4 +45,10 @@
-is $2$. Because $[P_b,P_{b'}]$ vanishes and $[P_b,X_{b'}]=-i\delta_{bb'}$, each
-application of $\operatorname{ad}_S$ appends one momentum factor and one nested commutator
-of hopping operators, which is a nonvanishing end-to-end current of norm $2$ along any
-path of distinct bonds; no finite order terminates the series. The single-oscillator
+is $2$. In each spin's one-particle matrices, writing $E_{xy}$ for the matrix
+unit, $h_b=E_{xy}+E_{yx}$ and $h_{b'}=E_{yz}+E_{zy}$. Commutation with $h_b$
+maps $h_{b'}$ to $E_{xz}-E_{zx}$ and maps that matrix back to $h_{b'}$.
+Thus $\operatorname{ad}_{T_b}^k(T_{b'})$ never vanishes. In the expansion of
+$\operatorname{ad}_S^k(H_\Lambda)$, the coefficient of $P_b^kX_{b'}$ comes from
+$gX_{b'}T_{b'}$ with $k$ commutations by $-i(g/K)P_bT_b$. Commuting through a
+phonon coordinate instead reduces the momentum degree; the quadratic phonon
+Hamiltonian and the coordinate-free terms do not contribute to this monomial.
+The coefficient is therefore $g(-ig/K)^k\operatorname{ad}_{T_b}^k(T_{b'})$,
+which is nonzero for $g\ne0$. The single-oscillator
@@ -31,9 +56,15 @@
-(iii) At $g=0$ the two spin species are independent, so the singlet-pair correlator
-factors into a square of the single-particle correlator, and Fourier inversion gives
-$G_{\Lambda_L,\beta}(r)$ as the stated lattice sum. Taking $L\to\infty$ turns the sum
-into a Riemann integral, and $\beta t\to\infty$ restricts it to the Fermi sea
-$\{\cos k_x+\cos k_y>0\}$ by dominated convergence because the Fermi surface has
-measure zero. In rotated coordinates $u=(k_x+k_y)/2$, $v=(k_x-k_y)/2$ the sea is the
-diamond $|u|<\pi/2$, $|v|<\pi/2$ up to a Jacobian $2$, and the two separated integrals
-give \eqref{eq:staircase}. Since $\pi^{-4}d^{-2}$ dominates $Aq^{d}$ for any $q<1$ at
-large $d$, the negative statement follows. As an outward-rounded rational check, at
+(iii) At $g=0$ the grand-canonical state factors over the two spins, and even $L$
+gives half filling at $\mu=0$ by bipartite particle-hole symmetry. The pair
+correlator is the square of the single-spin correlator. Fourier inversion gives
+\[
+G(r)=\frac{1}{L^2}\sum_{k\in(2\pi/L)\mathbb Z_L^2}
+\frac{e^{ik\cdot r}}{1+e^{\beta\varepsilon(k)}},\qquad
+\varepsilon(k)=-2t(\cos k_x+\cos k_y).
+\]
+Taking $L\to\infty$ turns the sum into a Riemann integral, and $\beta t\to\infty$
+restricts it to the Fermi sea $\{\cos k_x+\cos k_y>0\}$ by dominated convergence.
+In coordinates $u=(k_x+k_y)/2$, $v=(k_x-k_y)/2$ it becomes the square
+$|u|,|v|<\pi/2$ with Jacobian $2$. The two integrals with phase $(2m-1)u+v$
+give \eqref{eq:staircase}. For $m$ sufficiently large the limiting value exceeds
+$Aq^{d_m}$ strictly; choose $\beta t$ large and then an even $L\ge\max(4,2m)$ so
+the finite-volume value still exceeds it. As an outward-rounded rational check, at
```

## PDF record

| PDF | Pages | Bytes | SHA-256 |
| :-- | --: | --: | :-- |
| Historical `v1.2.0` | 29 | 287,920 | `9450e22ef9d0c36c376d6000dfedd77be1d7918278c1d10c314d30c6896ab3a7` |
| Readable `paper/main.pdf` | 34 | 348,409 | `7b74a5867644cacad082a296bc941d606aeb3a1d18e21ef4bfbdb74e22bd5e1d` |

The readable PDF uses a clean Git archive, Tectonic 0.17.0 and
`SOURCE_DATE_EPOCH=1795132800`. See [BUILD.md](BUILD.md#local-readable-working-copy)
for the independent archive build and byte comparison. The deposits and
`ADMITTED.sha256` are unchanged.

The preceding readable PDF also had 34 pages. Both figure sources and the
README figure export are unchanged. All 34 final pages were rendered at twice
scale and inspected; the two figures share page 2, and Tables 2 and 5 retain
their conditions and status columns on pages 11 and 21.
