# Scattering angles and collision counts with eclipses

A proposed solution to the quantitative probability and truncation question in [Physics Commons PC-11430](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11430). The target is the unboxed angular observable in [Demers and Liverani, §5.6.2](https://arxiv.org/pdf/2606.10155#page=27).

**With positive curvature the scattered angular density has an exponentially small tail in collision count, uniformly in the angle.** This remains true for eclipses and arbitrarily large physical escape regions. If strict convexity allows curvature to vanish, the method still gives controlled probabilities for every aperture. In that wider class even the second moment of the collision count can be infinite.

## Probability law

Place finitely many disjoint compact strictly convex obstacles with $C^3$ boundaries inside the radius $R$ disc in the plane. An incident oriented line is given by its velocity angle $\alpha$ and signed perpendicular offset $b$ from the origin. Let $g(\alpha,b)$ be its prescribed smooth probability density with respect to $d\alpha\,db$, and let $B$ be the maximum density on $|b|\le R$. Follow the first obstacle ahead, reflecting specularly, until the ray misses every remaining obstacle. Write $N$ for the hit count and $S$ for the map from the incoming to the final oriented line. Reversal of a line is $\mathcal R(\alpha,b)=(\alpha+\pi,-b)$.

A smooth density given at the visible first hit relative to the collision flux can also be used. The [first-collision convention](geometry.md#if-the-beam-density-is-given-at-first-collision) explains where to evaluate that weight.

For an aperture $\Theta$ and exactly $j\ge1$ hits, launch a parallel beam backwards from each output direction. The answer is
$$
 \Pr(N=j,\ \theta_{\rm out}\in\Theta)=\int_\Theta F_j(\theta)\,d\theta,\qquad
 F_j(\theta)=\int_{-R}^{R}
 {\bf1}_{\{N(\theta+\pi,b)=j\}}
 g\big(\mathcal R S(\theta+\pi,b)\big)\,db .
$$
Each integrand needs at most $j$ hits and a test for a next hit. Sum the densities for multiple counts. Direct rays with no hit retain the incident direction. If conditioning on having hit an obstacle, divide the scattered probabilities by the incident mass of all lines intersecting the obstacles.

Let $W_j(\alpha)$ be the width in offset of rays with at least $j$ hits at fixed incidence $\alpha$. The total error after retaining counts through $n$ satisfies
$$
 0\le \Pr(n<N<\infty,\ \theta_{\rm out}\in\Theta)
 \le B\int_\Theta W_{n+1}(\theta+\pi)\,d\theta
 \le B\min\left(2R|\Theta|,\frac{2P}{n+1}\right)
$$
where $P$ is total perimeter. This gives a finite stopping rule. The integral bound itself only needs tracing through the next collision. Each finite-count density is Lipschitz and the proof gives explicit quadrature errors.

For everywhere positive curvature, there are $C<\infty$ and $0<\rho<1$ with
$$
 \sum_{j>n}F_j(\theta)\le B W_{n+1}(\theta+\pi)\le BC\rho^n
$$
at every angle. Thus an interval of width $h$ has tail at most $h B C\rho^n$, and the total scattered density is Hölder continuous. The proof gives a direct geometric rate for well-separated configurations. For general configurations the exponential constants involve closed-billiard estimates. The finite-width bound and quadrature rules work without estimating those constants.

## Proof and numerical example

1. [Reversal, tangencies and quadrature](geometry.md) explains how convex minimization for a fixed list of obstacles bounds the number and speed of discontinuities in the offset integral, even when some candidate paths are blocked.
2. [Uniform angular tail](tail.md) compares physical paths to a closed auxiliary billiard up to escape. Sparse checks in this comparison yield a probability upper bound. The physical observable always stops immediately at escape.
3. [Vanishing curvature](flat.md) extends the finite-count law and proves the perimeter bound. A smooth eclipsed example has tail at least $c/(n^2\log n)$.
4. [The three-disc example](example.md) gives certified values by collision count for a detector of width 0.02 radians and the angular density at its centre. For uniform illumination of this example, the probability of one hit and arrival in that detector is about $0.000927$.

The result concerns the angular distribution and error from discarding large counts. It does not characterize the trapped set or assert a sharp asymptotic equivalent for each individual count.

## Reproduction and credit

The problem uses expert review. In an isolated Python 3.11 environment the following reproduces the example.

~~~sh
python3.11 -m pip install python-flint==0.9.0
python3.11 -IB -W error verify.py
~~~

See [recorded output](check.txt) and [research and verification notes](log.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
