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
Core statements: 15/20 unchanged; 20 current.
Corollaries and remarks: 12/18 unchanged; 18 current.
Proofs: 17/19 unchanged; 19 current.
Numbered displays: 63/63 unchanged; 63 current.
Missing original labels: []
Disclosure and data availability: byte-identical.
README disclosure line: byte-identical.
```

Against the preceding readable revision (`fd5296c`), all 20 core statements,
18 corollaries and remarks, and 63 numbered displays are unchanged. The only
proof difference is the singlet projector identity in `thm:routes`.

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

The exact old and new text is shown below against `origin/main`.

- `thm:witness`: the proof chooses $\delta=4\tau$ to bound the Fermi factor and obtains the coefficient $1/1200$ for that profile. The field definition itself still allows arbitrary positive spacing.
- `rem:nottceil`: the finite-ray bound from `eq:annealed4` is $8348/(675C^2)$; the exponentially small remainder in the sharper estimate vanishes in the limit, giving $248/(675C^2)$ only for the limsup. Both statements are at $\kappa=U/4$, $0\le t\le U/256$, $C\ge\sqrt{252}$ and $\Omega\le U/(64C)$.
- `rem:contour`: the trace comparison supplies an upper bound on a possible trace loss. A perimeter lower bound makes the upper bound grow but cannot give a lower bound on the actual loss.
- `thm:gc`: the convergent source expansion gives a holomorphic logarithm of the normalized partition function and thus a zero-free partition function on the disk. The log density is analytic there, not necessarily nonzero. The real-source estimate is unchanged.
- `thm:min-rep` (iv): at $\beta t=3$, the single-bond activity is at least $(\cosh(3)-1)/4>2$ for all $U_{\rm eff}>0$ as $\beta t^2/U_{\rm eff}\to0$. This defeats the single-bond small-activity estimate for the atomic-gap expansion, not a physical ceiling.
- `prop:nonmonotone`: the certified grand-canonical dimer comparisons depend on the observable and the chemical-potential convention. The canonical calculation evaluates just the off-diagonal correlator on $C_4$, numerically, not the susceptibility; see [the record amendment](records/uniform-ssh/AMENDMENT.md).
- `thm:routes` (ii) and its closing remark: the commutator norm is independent of $g$. The coefficient of $P_b^kX_{b'}$ is $g(-ig/K)^k\operatorname{ad}_{T_b}^k(T_{b'})$, nonzero for adjacent bonds and $g\ne0$. That repeated-bond term suffices; general nested walks need not be nonzero. The thermal momentum scale likewise diverges only for $g\ne0$.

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

thm:routes
--- origin/main
+++ readable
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

remark
--- origin/main
+++ readable
@@ -5,3 +5,2 @@
-Item (ii) says that a bond Lang-Firsov transformation is not a finite-order device for
-Peierls coupling, in contrast with the site coupling of \eqref{eq:H} where the
-transformation acts diagonally. Item (iii) is a statement about what a condition on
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
@@ -10,4 +10,5 @@
-$\frac14T_b^2=\frac12(1-P_{xy})=\frac14-2\mathbf S_x\cdot\mathbf S_y$, twice a singlet
-projector, and the four-site Heisenberg ring gives the same spectrum on the
-spin-balanced subspace, which is where the value $12$ is attained a second time. On
-the remaining invariant sectors the spectrum of $\Sigma_4$ is computed in exact
+$\frac14T_b^2=\frac12(1-P_{xy})=\frac14-\mathbf S_x\cdot\mathbf S_y$ is the singlet
+projector, where $P_{xy}=\frac12+2\mathbf S_x\cdot\mathbf S_y$ exchanges the two spins.
+The four-site Heisenberg ring gives the same spectrum on the spin-balanced subspace,
+where the value $12$ is attained a second time. On the remaining invariant sectors
+the spectrum of $\Sigma_4$ is computed in exact
@@ -26,4 +26,10 @@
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
```

## PDF record

| PDF | Pages | Bytes | SHA-256 |
| :-- | --: | --: | :-- |
| Historical `v1.2.0` | 29 | 287,920 | `9450e22ef9d0c36c376d6000dfedd77be1d7918278c1d10c314d30c6896ab3a7` |
| Readable `paper/main.pdf` | 34 | 342,611 | `705369f2e26f0ad521fa8bd2fec5b39cafb4de054c7307546da38d8176156ace` |

The readable PDF uses a clean Git archive, Tectonic 0.17.0 and
`SOURCE_DATE_EPOCH=1795132800`. See [BUILD.md](BUILD.md#local-readable-working-copy)
for the independent archive build and byte comparison. The deposits and
`ADMITTED.sha256` are unchanged.
