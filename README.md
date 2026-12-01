# Method obstructions to linear-in-frequency pairing ceilings in electron-phonon models

This paper asks whether the pair-ordering scale in electron-phonon models must fall linearly with phonon frequency as phonons slow. It proves that several specific proof routes fail or stop short: a fixed-field cumulant grows locally, annealing controls only its first coefficient, tested reflection kernels fail positivity, and a positive determinant does not control a conditional propagator. A weaker frequency-uniform high-temperature ceiling and several strong-coupling bounds are proved only under stated conditions. The proposed linear-in-frequency ceiling remains open: this paper neither proves nor disproves it, and it gives no physical counterexample or measured transition temperature.

![Route map: specific proof routes fail or remain limited; a weaker high-temperature ceiling survives while the linear-in-frequency ceiling stays open.](paper/figures/route-map.png)

| Result | Conditions | Status |
| :-- | :-- | :-- |
| Linear-in-frequency pairing ceiling | Spinful Holstein or bond-SSH on square tori; fixed nearest-neighbour hopping $t>0$ and coupling, regular density, and $\Omega\downarrow0$ | OPEN |
| Local first cumulant is at least $U\Omega^2/(1200\tau^3)$ | Spinful Holstein on an open three-site path with hopping $-t$, site relaxation energy $U>0$, $t>0$ and $0<\Omega\le\tau\le t/4$. Both endpoints have field $\delta/2$ and the middle has $-\delta/2+2t^2/\delta$, with $\delta=4\tau$. | PROVED; not a bound on pair decay |
| $k_BT_{\rm pair}\le1024(\lvert t\rvert+G_b)$ | Nearest-neighbour Hubbard-Holstein-SSH on square tori $L\ge4$; real $t,g,U_0,g_0,\mu$, $K>0$, $\beta,\Omega_b,\Omega_0>0$, with $G_b=g^2/K$ and $\beta(\lvert t\rvert+G_b)\le2^{-10}$. Canonical limits with $L_j\to\infty$ have $N_j/L_j^2\to n\in(0,2)$ or balanced spin sectors with $N_{j\sigma}/L_j^2\to a\in(0,1)$. | PROVED; constants CERTIFIED |

**Read:** [Readable working PDF](paper/main.pdf), 34 pages, 348,409 bytes.
SHA-256: `7b74a5867644cacad082a296bc941d606aeb3a1d18e21ef4bfbdb74e22bd5e1d`.
The DOIs below identify the historical `v1.2.0` deposits, not this PDF.
See [BUILD.md](BUILD.md#local-readable-working-copy) for the archive build.

Research record: [Method obstructions to linear-in-frequency pairing ceilings in electron-phonon models](https://supermatics.io/research/linear-pairing-ceiling-obstructions).

Davis Rens  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)  
Deposited version: 1.2.0

Paper DOI: <https://doi.org/10.5281/zenodo.24410350>  
Replay supplement DOI: <https://doi.org/10.5281/zenodo.24410349>  
Version 1.1.0: <https://doi.org/10.5281/zenodo.24409383> (paper), <https://doi.org/10.5281/zenodo.24409388> (supplement)  
Version 1.0.0: <https://doi.org/10.5281/zenodo.24408871> (paper), <https://doi.org/10.5281/zenodo.24408875> (supplement)  
Source: <https://github.com/SuperMatics-Inc/linear-pairing-ceiling-obstructions>

This repository accompanies the preprint *Method obstructions to linear-in-frequency pairing ceilings in electron-phonon models: integrated cumulants, positive determinants, and the vanishing effective attraction*. The manuscript source and bibliography are in `paper/`. The statement-to-source map is `CLAIMS.md`, and the build record is `BUILD.md`. The proof and replay records are grouped in `records/` as `static-mode`, `annealed-static`, `linear-fresh`, `puressh` and `uniform-ssh`, matching the obstruction groups and the surviving ceilings. `MANIFEST.sha256` pins every tracked file except itself. `ADMITTED.sha256` pins the historical release, not the current tree.

The historical `v1.2.0` deposit added the annealed-static analysis. The local manuscript retains that analysis and distinguishes the full-ray bound from the limsup, the failed reflection tests from the positive control, and the heuristic corridor comparison from the proved inequalities. The local errata do not change the deposits.

The version 1.0.0, 1.1.0 and 1.2.0 histories all remain retrievable here. The review records of the first two versions have been removed from the current tree, since a review cycle is part of the record of a version and not of the tree that ships beside it; they remain in the version 1.0.0 and 1.1.0 history and are downloadable from those tags.

## Mathematical scope

The paper asks whether the pair-ordering temperature of a Holstein or bond-SSH electron-phonon model can be bounded at a temperature scale proportional to the phonon frequency, uniformly in that frequency and at fixed hopping and coupling. That linear step remains open and the paper does not close it.

Four exact obstructions restrict which proof methods can reach such a bound.

*Fixed static fields.* The Holstein model allows arbitrary real static site fields. On the tuned open three-site profile in the table, the first local dynamic cumulant is at least `U Omega^2/(1200 tau^3)` at both endpoints. Embed the profile at `(0,0),(0,1),(0,2)` on a square torus of side at least four, using the same sufficiently large finite field everywhere else without modifying the hopping. At `(0,0)` the lower bound is `U Omega^2/(2400 tau^3)`.

*Annealed static field.* On square tori of side `L >= 4`, with `0 < kappa <= U/4`, `0 <= t <= kappa/64` and `sqrt(252) Omega <= tau <= U/64`, the average of the first coefficient over the exact interacting static marginal is at most `(62 U/(675 kappa) + 12) Omega^2/tau^2`. At `kappa = U/4` this is `8348 Omega^2/(675 tau^2) < (25/2) Omega^2/tau^2`. On admissible rays `tau = C Omega` with `C >= sqrt(252)` the upper bound is `8348/(675 C^2)`; the limsup as `Omega` tends to zero is at most `248/(675 C^2)`. The bound removes the divergence of this coefficient, not the need for a spatial-decay argument. At `beta = 1`, `t > 0` the direct dimer kernel has a negative `2 x 2` minor on `{-b,b}` for `b > 0`. The particle-hole dimer kernel and its square are positive semidefinite on real fields for every `beta > 0` and real `t`. At `beta = 1`, `t = 2` the particle-hole kernels on zero-flux `C_4` have negative `3 x 3` minors for the cut `(0,3),(1,2)` and the three fields specified in the theorem. The separating-contour and gapped-corridor syntheses are heuristic. The corridor inequalities are proved: `2^27 t^2/U <= 2^19 t` and `min(2^10 t, 2^27 t^2/U) <= 2^10 t` under `0 < kappa <= U/4` and `0 <= t <= kappa/64`.

*A positive determinant.* On a two-slice history the fermion determinant exceeds one, all monodromy eigenvalues are positive, and the magnitude of the conditional impurity Green function grows as `B^2/(2 v^2)` as `B` tends to infinity at fixed `v > 0`. At `B = 6`, `v = 1/2`, the interval-certified fixture gives `det(1+U) > 15` and `|G(1,0)_00| > 52.89`. This rules out uniform single-history control from positivity alone, not an annealed estimate.

*Pure bond-SSH.* With `U_0 = g_0 = 0`, the antiadiabatic instantaneous operator `-(g^2/2K) sum_b T_b^2` on the four-site ring has equal energies `-6g^2/K` at the bottoms of the `N_odd = 0` and `N_odd > 0` sectors, at `t = mu = 0` and particle number `N = 4`. Here `N_odd` counts singly occupied sites. The adjacent-bond hopping commutator has norm two. Nontermination of the bond Lang-Firsov expansion and divergence of its thermal momentum scale require `g != 0`. At `g = mu = 0`, `t > 0` and grand-canonical half filling on even square tori, the algebraic tail in the thermodynamic limit followed by the zero-temperature limit rules out hopping-independent exponential constants from small `beta G_b` alone.

In the high-temperature regime in the table, the pair correlator is at most `(341/103)(32/341)^d` for distinct sites, uniformly in the effective on-site interaction, both phonon frequencies, chemical potential and density. The canonical result applies to interior thermodynamic limits. Strong-coupling bounds give explicit minimum ceilings for `U_eff < 0` at all densities and for `U_eff > 0` at half filling, with further decay bounds in the stated dilute windows. Certified grand-canonical dimer comparisons refute non-increase in repulsive `U_0` for susceptibility and the off-diagonal correlator in the centered convention, and for the off-diagonal correlator in the uncentered convention.

The obstructions, the annealed first-coefficient bound and the corridor inequalities are PROVED. The reflection failures are PROVED with finite certificates for the tested minors. The contour and corridor syntheses are HEURISTIC. The uniform and canonical ceilings and the strong-coupling bounds are PROVED, with their constants checked in the replay. The grand-canonical dimer refutation is CERTIFIED by exact rational and interval computation. The canonical `C_4`, `N = 4` comparison is NUMERICAL, concerns only the off-diagonal correlator, and is not part of any proof.

The bounds are on the model quantities `T_pair` and `T_lin`. They are not bounds on a measured transition temperature, they confirm no superconductor, and they make no materials claim. The replays check finite algebraic statements, exact rational identities, outward-rounded intervals and finite-matrix diagnostics with guarded mutants; they do not formalize the analytic arguments, and the finite-matrix computations are numerical sanity checks that are not part of any proof.

### Errata to version 1.2.0

The fixed-field witness uses `delta = 4 tau`. The annealed constant `248/(675 C^2)` bounds the limsup, not the full ray. The contour comparison bounds the possible trace loss from above, not below. The source partition function is zero-free; its log density is analytic, not asserted to be zero-free. The Mott-edge calculation obstructs the atomic-gap expansion, not a physical ceiling. The canonical `C_4` comparison is numerical and off-diagonal only. Bond Lang-Firsov nontermination and the diverging thermal momentum scale require nonzero bond coupling. See [Statement corrections](CHANGES-READABLE.md#statement-corrections) for the exact changes and their reasons.

In the pure bond-SSH gap proof, on the singly occupied spin sector, $T_b^2/4=(1-P_{xy})/2=1/4-\mathbf S_x\cdot\mathbf S_y$ is the singlet projector. Version 1.2.0 printed an extra factor of two in the spin term and called it twice the projector. Both sector minima and the zero-gap conclusion are unchanged. See [Proof corrections](CHANGES-READABLE.md#proof-corrections).

- The squared particle-hole kernel is diagonally similar to the **signed** matrix with entries `K_direct(u,-v)`, not the ordinary direct-kernel principal matrix with entries `K_direct(u,v)`.
- The particle-hole ring counterexample uses zero flux, `beta = 1`, `t = 2`, the specified reflection cut and three stated half-fields. Its lift requires the cut to preserve an induced crossing `C_4` with that reflection and permit common exterior pins on the two half-fields. The direct dimer failure makes no claim about every cut.
- The four dimer energies in the particle-hole Gibbs trace are centered one-spin **Fock** energies. The two one-particle energies are `m +/- rho`. The dimer positivity result is unchanged.
- The pure bond-SSH zero gap is the difference between the two minima of the stated instantaneous operator on the separate `C_4` fixture. The allowed square tori have `L >= 4`, not four sites. This calculation does not rule out gaps for other operators or geometries and is not a gap above the full ground eigenspace. The instantaneous limit uses a vacuum projection, not independent shifted bond oscillators; the free half-filled comparison uses even tori.

## Records

| Record | Directory | Contents |
| :-- | :-- | :-- |
| `static-mode` | `records/static-mode/` | Exact first dynamic cumulant in the Holstein model with arbitrary real static site fields: the three-site resonance witness, its square-torus embedding, exact rational constant guards, and numerical covariance and Hessian diagnostics. |
| `annealed-static` | `records/annealed-static/` | Annealed static field: defect rarity, the gapped expansion, the adaptive buffer, the annealed first-cumulant bound and its rational constants, the reflection-kernel minors of the dimer and of the four-site ring, the separating-contour synthesis, and the gapped corridor. |
| `linear-fresh` | `records/linear-fresh/` | Interacting nonzero-Matsubara sum rule, the two-slice conditional amplification witness, its interval-certified fixture, the finite-matrix Ward and Schur algebra with the auxiliary-series enclosure, and two static dimer anchors. |
| `puressh` | `records/puressh/` | Finite-temperature and canonical bond-SSH record: the frequency-uniform pair bound at vanishing effective attraction, the exact constants, and the three obstructed routes together with the finite exact-diagonalisation checks. |
| `uniform-ssh` | `records/uniform-ssh/` | Hubbard-Holstein-SSH record: the pair ceiling uniform in the effective on-site interaction, its certified constants, the canonical transfer, the minimum ceilings for attractive and repulsive interactions, the exact dimer refutation of monotonicity, and the finite `C_4` statement. |

## Replay

Python 3.12 is used with pinned dependencies: `numpy==2.5.5`, `scipy==1.18.1`, `sympy==1.14.0`, `mpmath==1.4.1`, `python-flint==0.9.0`. From the repository root:

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 mpmath==1.4.1 python-flint==0.9.0
python -m pip install --no-deps sympy==1.14.0
(cd records/static-mode && python -B replay.py)
(cd records/annealed-static && python -B replay.py && python -B replay.py --all-mutants && python -B independent.py)
(cd records/linear-fresh && python -B replay.py && python -B replay.py --all-mutants && python -B independent.py)
(cd records/puressh && python -B replay.py && python -B replay.py --all-mutants && python -B ed_check.py)
(cd records/uniform-ssh && python -B replay.py && python -B replay.py --all-mutants)
```

`records/uniform-ssh/replay.py` uses the Python standard library only, so its two commands need no third-party package. The other records use `numpy`, `scipy`, `mpmath` and `python-flint`.

`sympy` is installed without its dependency solver because it declares `mpmath<1.4` while this suite runs on `mpmath==1.4.1`; its only runtime requirement is `mpmath` itself.

Every command above exits 0 on a correct tree. In each record `replay.py` exits 0 when its fixtures pass, and the guarded-mutant drivers reject every corrupted variant, 14 in `annealed-static`, 16 in `linear-fresh`, 12 in `puressh` and 8 in `uniform-ssh`, each rejected run exiting 1. `records/annealed-static/CHECKS.txt` records the exercised commands of that record with their exit codes and retained output. `records/static-mode/CHECKS.txt` records the retained failure of the first run of that replay and the numerically diagnosed fix that resolved it.

CI (`.github/workflows/ci.yml`) verifies `MANIFEST.sha256` and `ADMITTED.sha256`, runs the replays above and pins their pass markers, applies the public prose safeguards to the manuscript and to the release-level prose files, and builds the paper with Tectonic, failing on any overfull box, underfull box or undefined reference.

## Disclosure and review

AI agents generated the proofs, code, and manuscript drafts under D. Rens' direction. Separate AI agents performed the independent reviews. This preprint has not been peer reviewed.

The independent review of the version 3 text returned `PASS-WITH-MINOR-FIXES` (0 P0, 0 P1, 1 P2, 1 P3); both minor findings were applied before release, and the reviewed and released bytes are recorded in `BUILD.md`. The reviewed source records are described in `CLAIMS.md`.

## Rights

The manuscript text and bibliography in `paper/` are distributed under CC-BY-4.0 through the paper record. The replay code, records and other software materials in this repository are distributed under Apache-2.0. The paper's license does not change the software license.
