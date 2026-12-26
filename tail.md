# Exponential control for every outgoing angle

Continue with the setting of [the geometric argument](geometry.md). We establish constants $C<\infty$ and $0<\rho<1$ depending only on the obstacle configuration such that
$$
 \sup_{\alpha} W_{n+1}(\alpha)\le C\rho^n\qquad (n\ge0).
\tag{9}
$$
This is an estimate on impact-parameter length for **each** parallel beam. Averaging over incidence is unnecessary.

## A closed comparison billiard

Construct an auxiliary periodic finite-horizon gas that agrees with all flights between the given obstacles. Begin with discs of radius $2/5$ at $\mathbb Z^2$ and radius $1/5$ at $(1/2,1/2)+\mathbb Z^2$. They are disjoint. Every line hits an interior. Irrational directions are dense on the torus. Along a primitive lattice direction $w$ with $|w|\ge\sqrt 2$, the spacing of lattice rows is $1/|w|<4/5$. The two axial directions are blocked by the two staggered rows. Thus there exists $H<\infty$ such that every segment of length $H$ hits an interior. Otherwise recenter arbitrarily long clear segments modulo the lattice and take a converging subsequence of midpoints and directions.

Choose a large integer $L>2(R+2)+H$ and repeat the original cluster at $L\mathbb Z^2$. At each cluster delete all background discs with centres within $R+1$ of its centre. The deleted discs lie in the radius $R+2$ ball. All remaining background obstacles are outside the radius $R$ ball. The modified periodic gas is still finite-horizon. A free segment cannot go between two distinct modified balls because the intact gap exceeds $H$. A straight segment meets any one ball in an interval of length at most $2(R+2)$ and has intact portions of length at most $H$ at either end. The billiard on the resulting square torus has finitely many disjoint smooth scatterers of strictly positive curvature.

Let $T$ be its collision map. Each postcollision state belongs either to an original component $O$ or a background component $U$. Starting at an original collision, any next physical collision with another original obstacle follows a segment inside the radius $R$ ball. The map $T$ makes precisely that step. If the physical ray escapes, it meets a background obstacle before any other cluster. Hence the physical event of at least $n+1$ hits after launch requires the first hit and the next $n$ collision states to be original. We will majorize this event by checking only a subset of those states. No continued trajectory after an encounter with the background is used in the physical scattering law.

## Closed-system results used

Use the standard-pair estimates in [Dolgopyat and Nándori, §2, pp. 4–6, Lemmas 1–2](https://math.umd.edu/~dolgop/Lorentz_tube.pdf#page=5). They concern the closed finite-horizon torus map, which here can be rescaled to period one. See also [Demers and Liverani, (H1)–(H2)](https://arxiv.org/pdf/2104.06947#page=8) for the unstable cones and homogeneous curves, and [Chernov and Dolgopyat, §§6–7](https://math.umd.edu/~dolgop/LorLog3.pdf#page=29) for the standard family notation and uniformity of equidistribution.

A standard family is a weighted collection of suitably short homogeneous unstable curves carrying regular probability densities. The associated measure is the mixture. We use both probabilities and unnormalized collections. For a family $\mathcal G$, let
$$
 Z(\mathcal G)=\sup_{\epsilon>0}\frac{\text{mass within arclength }\epsilon
 \text{ of a component end}}{\epsilon}.
$$
Each curve is counted with its own weight. This quantity is subadditive under joining collections, homogeneous under scaling and cannot increase on discarding whole curves. The following are the only statistical inputs.

**Growth.** The image under $T^l$ has a standard family decomposition, with
$$
 Z(T^l\mathcal G)\le C_1\sigma^l Z(\mathcal G)+C_2
 \qquad(0<\sigma<1)
\tag{10}
$$
for probability families. The invariant collision probability $\mu$ has a representation $\mathcal G_0$ with finite $Z_0$.

**Equidistribution.** For probability families with $Z$ below a sufficiently large fixed bound, the integrals of a fixed dynamically Hölder function after $l$ steps converge uniformly to the invariant integral. The test function used here is $1_U$, constant on each of the disjoint collision components. The same convergence applies for any larger fixed finite initial bound on $Z$ by first iterating (10) a fixed number of times.

We next check carefully why the initial beam may be compared with such families and why a large removed mass causes no difficulty.

## A uniform family for the first collision

Fix the incident direction $\alpha$. On each original obstacle consider its entire illuminated arc, allowing points hidden by other obstacles. This can only increase the offset measure. Write $r$ for arclength, $\eta(r)$ for the outward normal angle with derivative equal to curvature, and $\varphi$ for the reflected angle relative to the normal. On this arc
$$
 \varphi=\eta+\pi-\alpha\pmod{2\pi},\quad
 \frac{d\varphi}{dr}=\kappa(r),\qquad |db|=\cos\varphi\,dr.
$$
The graph lies in the standard unstable cone and has uniformly bounded curvature by the $C^3$ assumption. In the usual cone bounds the slope lies between the minimum curvature and the maximum curvature plus the reciprocal minimum flight length. The smooth-curve bound can be taken sufficiently large for these graphs.

Cut at the chart ends, into short arcs and at the homogeneity strip boundaries $\varphi=\pm(\pi/2-j^{-2})$ for large integers $j$. The graph is monotone and the number of pieces per strip is uniformly bounded. Even if cuts by the one-step forward and backward grazing curves are included, this bound remains finite uniformly in the angle. Only finitely many target copies are within the horizon. Backward grazing is a tangency of the fixed incident line, and forward grazing is controlled by the one-prior-hit argument in (6) for this finite list of targets. For each arc use constant density with respect to graph arclength, equal to the supremum of $\cos\varphi$ on that piece. It dominates the required measure since graph arclength dominates $dr$. After normalization on each arc the density satisfies the standard-pair distortion condition trivially.

The total mass $M_\alpha$ is bounded above uniformly, and bounded away from zero because it dominates the projected width of any one obstacle, which contains a fixed small disc. A piece with constant density $u$ contributes at most $2u$ to the unnormalized $Z$ estimate. In strip $j$ its density is $O(j^{-2})$. Thus the normalized probability family $\mathcal G_\alpha$ has $Z$ bounded uniformly in $\alpha$. The actual postcollision impact measure is dominated by $M_\alpha\mathcal G_\alpha$, with no conditioning on how much of the beam gets through the eclipses.

## Sparse checks and a probability majorant

The collision measure of the background is positive because its boundary has positive length. Put $q=1-\mu(U)/2$, so $1/2\le q<1$. Choose a finite constant $K$ larger than both the uniform bound on $Z(\mathcal G_\alpha)$ and $(1+C_2)/q+Z_0$. Fix an integer $l$ large enough that **every** probability family with $Z\le K$ satisfies
$$
 Z(T^l\mathcal G)\le1+C_2,\qquad
 (T^l_*\mathcal G)(U)\ge \mu(U)/2.
$$
This follows from the two closed-system estimates above.

Let $\mathcal H$ be the image family after $l$ steps with the background components discarded. Its mass $p$ is at most $q$. Each smooth image curve lies on a single collision component, so discarding introduces no cuts. In particular $Z(\mathcal H)\le1+C_2$. The probability family
$$
 \mathcal G'=\frac{\mathcal H+(q-p)\mathcal G_0}{q}
$$
satisfies $Z(\mathcal G')\le (1+C_2)/q+Z_0<K$ and $q\mathcal G'$ dominates $\mathcal H$ as a measure. This works even for $p=0$. The linear operation on measures $\nu\mapsto 1_O\,T^l_*\nu$ is positive. Its $j$-fold iterate on $\mathcal G_\alpha$ is therefore dominated by $q^j$ times a probability family, by induction.

Every ray counted by $W_{n+1}$ passes these checks at steps $l,2l,\ldots,\lfloor n/l\rfloor l$ after the first collision. Hence
$$
 W_{n+1}(\alpha)\le M_\alpha q^{\lfloor n/l\rfloor}.
$$
This proves (9) with $\rho=q^{1/l}$ and $C=(\sup_\alpha M_\alpha)/q$. In particular the set of trapped incoming offsets at each direction is null. The comparison uses equidistribution only for the closed system. This proof permits arbitrary physical hole size and does not assume a regular law conditional on survival.

## Consequences for angle measurements

With $F_j$ denoting (1) for the single count $j$,
$$
 0\le \sum_{j>n}F_j(\theta)\le B\,W_{n+1}(\theta+\pi)\le BC\rho^n.
\tag{11}
$$
This gives a uniformly convergent series for the scattered density. It is Hölder continuous. Indeed (7) for counts 1 through $n$ is bounded by $C_g(m+1)^n$ by the explicit counting formulas. For angular distance $s\in(0,1)$, bound the difference of partial sums by $C_g(m+1)^n s$ and the remaining difference by $2BC\rho^n$. Taking $n$ within one of $\log(1/s)/\log((m+1)/\rho)$ gives Hölder exponent $\log(1/\rho)/\log((m+1)/\rho)$. These statements hold for all scattered rays. Direct rays with no hit can be added separately by integrating $g$ outside the union of the projected obstacles.
