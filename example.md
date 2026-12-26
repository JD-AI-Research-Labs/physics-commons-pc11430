# Certified scattering from three discs

Use unit discs centred at
$$
 (-4,0),\qquad (4,0),\qquad (0,7/4).
$$
The third reaches down to height $3/4$, inside the convex hull of the other two. Thus the obstacles are disjoint and there is an eclipse. The minimum free distance exceeds two. Formula (5) with $d=2,\ k=1$ gives $W_{n+1}\le 3\pi (2/5)^n$.

Launch with uniform direction and uniform signed offset in $[-6,6]$, independently. The density $1/(24\pi)$ on the launch cylinder is constant near every ray that hits an obstacle. Probabilities below include the overall probability of hitting something. We report only scattered arrivals. By [reversal](geometry.md), the angular density at $\theta$ for exactly $n$ hits is the length of the offset set with $n$ hits for parallel reverse illumination at $\theta+\pi$, times $1/(24\pi)$. The entire mass above $n$ has density $W_{n+1}(\theta+\pi)/(24\pi)$, since the trapped set in each direction has zero length.

## A detector of width 0.02 radians

For the interval $[\pi-0.01,\pi+0.01]$ the following integers give lower and upper bounds on probabilities after division by $100\pi\,2^{27}$.

| Hits | Lower numerator | Upper numerator |
| --- | ---: | ---: |
| 1 | 39,077,399 | 39,092,414 |
| 2 | 2,401,993 | 2,435,386 |
| 3 or more | 655,161 | 688,554 |

For an independent check let $\alpha$ be the reverse angle near zero. The disc projections onto the offset axis are intervals of radius one about $4\sin\alpha,-4\sin\alpha,(7/4)\cos\alpha$. They overlap in a connected union of width $2+(7/4)\cos\alpha+4|\sin\alpha|$ throughout the detector. With $a=1/100$ the exact total scattered probability in the aperture is therefore
$$
 \frac{4a+(7/2)\sin a+8(1-\cos a)}{24\pi}
 \simeq 0.0010000157782246.
$$
This only checks the aggregate. Resolving the number of hits uses the collision test below.

## Angular density at the central direction

At $\theta=\pi$ the reverse rays run to the right and the union of offsets is $[-1,11/4]$. The following lower and upper integers must be multiplied by $15/(4\cdot 2^{40}\cdot24\pi)$ to obtain density bounds per radian.

| Hits | Lower units | Upper units |
| --- | ---: | ---: |
| 1 | 1,018,787,388,394 | 1,018,787,388,402 |
| 2 | 63,310,146,303 | 63,310,146,325 |
| 3 | 14,182,070,252 | 14,182,070,314 |
| 4 | 2,554,826,538 | 2,554,826,728 |
| 5 | 545,638,988 | 545,639,583 |
| 6 or more | 131,556,706 | 131,557,301 |

For example, the density contribution from **all** paths with more than five collisions is about $5.951\times10^{-6}$ per radian.

## Certification method

[verify.py](verify.py) uses 128-bit Arb ball arithmetic. For line $(v,b)$ and centre $c$, let $p=b-c\cdot Jv$. A transverse intersection requires $|p|<1$. Distinct intersected discs give disjoint chords in the line, so the order of the chords is the order of the projections of their centres onto $v$. Initially all discs are ahead of the launch plane. After a hit discard the old disc and take only centres whose projections exceed that of the last centre. This is valid since the outgoing point is the forward end of the last disc's chord. Take the nearest eligible projected centre.

At the next hit the outward normal is $-\sqrt{1-p^2}\,v+pJv$. Reflection then gives
$$
 v'=(2p^2-1)v+2p\sqrt{1-p^2}\,Jv,\qquad
 b'=p+c\cdot Jv'.
$$
The second formula follows because reflection in a circle preserves signed offset relative to its centre. The procedure requires only projections, arithmetic and a square root after the initial direction is enclosed.

The aperture test splits $[-1/100,1/100]$ into $2^{10}$ angular bins and adaptively bisects $[-6,6]$ to depth at most 17. The uniform probability of one finest rectangle is $1/(100\pi\,2^{27})$. The central-direction test bisects $[-1,11/4]$ to depth at most 40. Every offset or rectangle is enclosed as a whole. A decision needs strict comparisons certifying front, hit or miss and chord ordering. Subdivide on uncertainty. At the depth limit give an undecided cell zero weight in every lower bound and its full weight in every upper category still possible after the guaranteed hits. There is no need to classify individual grazing rays. Once the first hit beyond the cutoff is certified, the cell counts in the tail. Endpoints shared by subdivision cells have measure zero.

The integer bounds above are the primary result. [check.txt](check.txt) also shows the outward-rounded decimal intervals and counts of unresolved finest cells.

A second check of the one-hit category uses the incident height directly. Away from the grazing endpoints, horizontal lines with $-1<b<1$ hit the left disc first and those with $1<b<11/4$ hit the upper disc first. The Cartesian calculation uses the actual first contact $q$ and normal to reflect $v$ to $v'$. A further disc centred at $c$ is hit if $(c-q)\cdot v'>0$ and $1-|c-q|^2+((c-q)\cdot v')^2>0$. This independently encloses the one-hit width in units of $2^{-48}$ and checks containment in the central-direction bounds above.
