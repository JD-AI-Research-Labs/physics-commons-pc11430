# Research and verification notes, 26 December 2026 UTC

## Scope and comparison

I read the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt) and the [PC-11430 entry](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11430) in the [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json). The entry is open under ID PC-011430 and uses expert review. The [contributions index](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) and searches of the project issues under both number formats and “eclipse” with “billiards” turned up no earlier submission on it.

Candidate problems included PC-11501 on extinction of activated walkers and PC-14347 on the small-hole expansion. PC-11430 had a useful measurable target. An estimate proportional to the detector aperture would still control angular density as the aperture narrows. A worked eclipse geometry would also allow an independent check.

[Demers and Liverani, §5.6.2, equation (5.18) and §8.4](https://arxiv.org/pdf/2606.10155#page=27) describe the angular observable and the difficulty of a large opening. Their [projective-cones paper, §§8.2–8.4](https://arxiv.org/pdf/2104.06947#page=61) considers a boxed device. I searched for scattering with eclipses, open dispersing billiards, angular escape probabilities, large holes and no-eclipse hypotheses. I did not find the uniform angular estimate below in those searches. This is a limited comparison, with no assertion of exhaustive priority.

## Construction

* A bound on the equilibrium area of long itineraries alone would lose the aperture factor. Reversing the beam instead gives a family of parallel incoming rays for each fixed outgoing direction.
* I considered periodizing the cluster with wide open corridors. A finite-horizon completion simplifies the proof. A periodic background outside a protected ball leaves every physical flight between original obstacles intact. One can discard paths only at sparse checkpoints for an upper bound. Replenishing the surviving subprobability avoids an uncontrolled normalization after severe losses.
* The derivative estimate alone gives a useful explicit exponential bound for separated obstacles. For arbitrary gaps the proof instead uses the standard-family growth and equidistribution estimates of [Dolgopyat and Nándori, §2, Lemmas 1–2](https://math.umd.edu/~dolgop/Lorentz_tube.pdf#page=5).
* To control grazing, I first considered excluding small incidence factors. An argument using the convex length functional controls the number of switching rays. Comparison of two infinitesimal variations then bounds their slopes through the same reflection matrices that amplify angle derivatives.
* A strictly convex curve may contain isolated points with vanishing curvature. The finite-count argument survives with a growing variation constant. Counting disjoint images of the incident set gives a first-moment bound. This is a collision-count version of the flux argument related to [Stoyanov's Santaló formula](https://arxiv.org/abs/1601.03828) for billiard trajectories. A pair of nearly parallel faces with infinitely flat centres shows why a general exponential assertion would be too strong.
* For the computational check, I chose three discs whose projections overlap and traced the reverse rays. Counting unresolved input intervals on both sides of each claim allows certified probabilities even at arbitrarily close grazing encounters.

## Reproduction and audit

I used Python 3.11 and python-flint 0.9.0. The independent angular and Cartesian formulas, parameter grids, normalization and rounding rules are specified in [the worked example](example.md). From the root of these materials I ran

~~~sh
python3.11 -IB -W error verify.py
~~~

[The recorded output](check.txt) includes both tables, the interval totals, and the number of cells left unresolved. These cells contribute only to the appropriate upper bounds. The code at 128 bits checked 25,703 horizontal intervals and 477,768 aperture rectangles, counting intermediate subdivisions. At the finest level, 595 and 33,393 cells respectively were unresolved. As a sensitivity check I repeated the same program in memory with the working precision increased.

~~~sh
python3.11 -IB -W error -c "from pathlib import Path; exec(Path('verify.py').read_text().replace('ctx.prec = 128', 'ctx.prec = 192'))"
~~~

**First pass.** Separated the positive-curvature hypothesis from strict convexity allowing flat points. The exponential comparison uses the former. Added the integrated error bound and counterexample for the wider class, and clarified the first-hit weighting convention. Checked containment against a second one-hit calculation in Cartesian coordinates and added an explicit positive-radicand guard before evaluating the reflection. The aperture test checks the aggregate against the independently integrated projection formula. Updated the text and output to match the final mesh and the single infinitely flat example.

**Second pass, final proof and program.** Rechecked the statement and prior-submission searches, the primary references for the physical observable, cone convention, growth and equidistribution, and the proof from incoming lines to angular probabilities. Verified the reversal sign and unit Jacobian, convex minimizers on disconnected visibility sets, counting and motion of grazing lines, both derivative estimates, the finite-horizon completion, the uniform endpoint bound and the probability majorant after severe losses. Rechecked the separate flat-point proof, including backward escape, injectivity on the thin strip and the divergent second moment. Recomputed the detector normalization and checked every table entry against the output. The 128- and 192-bit commands reproduced the recorded output, including the Cartesian comparison and the independent total probability. No further finding. These checks are internal and the result remains subject to expert review.

**Integrated review.** Added the explicit conversion for an initial density relative to normalized collision measure and the indexing from a first-hit section. Repeated the full review against the catalogue and source. Independently checked flux, velocity signs, transversality, angular variation, the number of switching lines, the closed comparison and the uniform standard-family bounds, the role of positive curvature, the flat construction, numerical normalization and uncertainty. Repeated both precisions and compared the complete outputs with the archived table. No remaining issue identified.
