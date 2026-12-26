# What if strict convexity allows zero curvature?

The [geometric argument](geometry.md) and [exponential bound](tail.md) were stated for positive curvature. For a smooth strictly convex body in the sense of convex geometry there need not be a positive lower bound on curvature. Here we retain strict convexity, including the absence of boundary segments, but allow vanishing curvature. We obtain the same probability formula, explicit finite-count quadrature and an integrated tail estimate. An example with two facing flat points shows why exponential decay cannot be asserted in this full class.

## The finite-count law still works

Reflection (2), reversibility and the convex minimization (4) are unchanged. Strict support at a regular collision is sufficient for the uniqueness argument. We give constants replacing those in (6)–(8).

For each obstacle the outward normal gives a continuous bijection between the boundary and the unit circle. Its inverse is uniformly continuous, including in the boundary arclength metric. Choose $\eta\in(0,\pi)$ so small that any normal-angle arc of length at most $\eta$ corresponds to a boundary arc of length less than $2d$ on every obstacle. This is possible by continuity of the inverse on the circle. Equivalently, one can take a positive lower bound on angular changes along arcs of a fixed positive arclength smaller than both $2d$ and half the shortest perimeter, and halve it. In the proof of (6), integration in boundary arclength gives
$$
 |(z(v')-z(v))\cdot(v'-v)|\le
 \text{arc length}\,(1-\cos\Delta).
$$
Indeed the normal angle is monotone, so throughout this arc the tangent is parallel, up to sign, to an intermediate direction. Thus distinct rays in the tangency count must be separated by more than $\eta$. Equation (6) holds with
$$
 T_n=2m\lceil2\pi/\eta\rceil\sum_{j=0}^n M_j.
$$

Put $K_j=(2j-1)R$ and $A_n=(2n+1)R$. Immediately after hit $j$, the variation with respect to the offset satisfies $|Q_b|\ge1$, and $|P_b|$ is nondecreasing. Their signs agree whenever nonzero after removing the common reflection sign. Since the flight lengths between hits are at most $2R$, (2) gives
$$
 |Q_b|\le1+2R(j-1)|P_b|,\qquad
 |Q_\alpha|\le K_j|Q_b|,\qquad |P_\alpha|\le1+K_j|P_b|.
$$
For the last two estimates start at hit one as in (3). A free flight of length $\ell$ adds at most the extra $\ell$ from the 1 in the bound on $|P_\alpha|$, which is absorbed by increasing $K_j$ by $2R$. Reflection preserves the estimates with the new constant.

At a forward tangency of length $\ell\le2R$, the derivative $Q_b+\ell P_b$ is still nonzero and the graph slope is at most $A_n$ for $j\le n$. The support projection is differentiable even here. For a given direction, evaluate each of two nearby support functions at the other's support point to sandwich the difference quotient. The support points converge by uniqueness, giving the derivative of the projection with the contact point held fixed. This derivative is continuous. Thus the implicit graph argument of the geometric proof does not require differentiability of the support point itself.

For a regular exit with $1\le j\le n$, let $D_{g,n}=\sup|\partial_\alpha g|+A_n\sup|\partial_b g|$. By the offset differential after (3), the integrand derivatives in offset and angle are bounded respectively by
$$
 D_{g,n}(1/A_n+|P_b|),\qquad D_{g,n}(1+A_n|P_b|).
$$
The integral bound $H_n$ on $|P_b|$ still follows from injectivity for a fixed list. An angle derivative can vanish, but the angle on a regular branch still traverses its image monotonically. Equations (7)–(8) follow with $A_n$ in place of $A$ and
$$
 V_n=2BT_n+D_{g,n}(2R/A_n+H_n).
$$
This proves the finite-count assertion for the larger class, including the measure-zero property used in (1).

## A uniform integrated estimate

Let $P$ denote the total perimeter. For each $j\ge1$ map the incoming lines having at least $j$ hits to their states just after hit $j$. Their line measure $db\,d\alpha$ becomes $\cos\varphi\,dr\,d\varphi$ by the Jacobian in part 1. The images for different $j$ are disjoint up to null sets. Indeed from such a state the backward sequence is unique and reaches an unobstructed line to infinity after precisely the indicated number of reflections, counting the current one. This proves
$$
 \int_0^{2\pi}\sum_{j\ge1} W_j(\alpha)\,d\alpha\le 2P.
\tag{12}
$$
In particular trapped incident rays have zero area. For any aperture $\Theta$, the probability of an outgoing ray with more than $n$ hits in that aperture is at most
$$
 B\int_\Theta W_{n+1}(\theta+\pi)\,d\theta
 \le B\min\left(2R|\Theta|,\frac{2P}{n+1}\right).
\tag{13}
$$
The integral on the left can be computed using only the first $n+1$ encounters, with the quadrature bounds just proved. The total tail is even $o(1/n)$ because the integrated widths are nonincreasing and summable. The exact law for arbitrary apertures follows by summing (1), with (13) giving uniform absolute control on the error. A pointwise exponential majorant is unnecessary for this conclusion.

## A smooth eclipsed configuration with infinite second moment

Consider the two bodies
$$
 K_\pm=\{(x,y):(x\mp2)^2+\Phi(y)\le1\},\qquad
 \Phi(y)=c\int_0^{|y|}(|y|-s)e^{-1/s^2}\,ds ,
$$
where $c>0$ makes $\Phi(1)=1$. This even function is smooth with $\Phi''(y)=c e^{-1/y^2}$ extended by zero at the origin. It is strictly convex, and the gradients of the defining functions do not vanish on the boundaries. The bodies are smooth and strictly convex, with flat points on the horizontal axis. Add unit discs centred at $(-2,-6)$ and $(-2,-12)$. The former blocks lines between the left body and the lower disc. All four obstacles are disjoint and at pairwise distances at least two.

Use a smooth incident probability density bounded below on the lines meeting them, for example a normalized positive Gaussian in offset and uniform angle. We claim that for a constant $c_0>0$ and all sufficiently large $n$,
$$
 \Pr(N>n)\ge \frac{c_0}{n^2\log n}.
\tag{14}
$$

Put $\epsilon=(12\log n)^{-1/2}$ and $a=\epsilon/(100n)$. Immediately after hitting the right face of $K_-$ take the strip
$$
 \epsilon\le y\le\epsilon+a,\qquad
 -2a\le v_y\le-a,\qquad v_x>0.
$$
Its outgoing collision measure is at least a constant times $a^2$ since the normal component is bounded away from zero and both parameter intervals have length $a$.

The next $n$ hits occur between the two facing bodies with $\epsilon/2\le y\le2\epsilon$. Here are details of the induction. In that band
$$
 0\le \Phi'(y)\le 2c\epsilon e^{-1/(4\epsilon^2)}=2c\epsilon n^{-3}.
$$
The upward component of either outward normal is therefore $O(\epsilon n^{-3})$, since the absolute horizontal derivative of the defining function tends uniformly to two in the band. Each reflection increases vertical velocity by at most $C\epsilon n^{-3}$. Over $n$ hits this is $o(a)$. Thus the vertical velocity remains negative with magnitude at most $2a$. Each outgoing ray points toward the opposite body because the facing normals are uniformly close to horizontal and incidence is nearly normal. It would cross the opposite centre abscissa in less than six time units, with vertical displacement at most $12a$ per flight. Even over $n$ such flights the displacement is at most $12na<\epsilon/2$. Thus the prospective crossing lies inside the opposite body, proving the next hit exists, is transverse and stays in the band. This closes the induction.

Trace a strip state backwards through the current collision. The resulting upward velocity is at least $a$, since the forward reflection had increased the vertical component. All further backward collisions while moving upward have nonnegative vertical normal component and increase or preserve this upward speed. The added discs remain below. The distance between successive bodies is at least two, so the first preceding collision, if any, is already above $\epsilon+a$. The ray eventually escapes backwards since heights increase without bound along an infinite sequence of such flights. Thus each strip state comes from infinity and the same incoming line cannot produce two strip states. Grazings can be discarded by the collision measure Jacobian and the nullity of the one-step grazing set, then countable union.

Pulling the strip back to incoming lines therefore preserves its area without multiplicity. Multiply by the positive lower density bound and use (12) to discard any forward-trapped rays. This proves (14) since $a^2=1/(120000 n^2\log n)$. The mean count is finite by (12) but the second moment diverges by summation of $(2n+1)\Pr(N>n)$. In particular no exponential tail estimate can hold for all smooth strictly convex bodies in the sense allowing flat points.
