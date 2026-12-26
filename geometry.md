# Reversal and bounds for a finite set of collision counts

Let $m\ge1$ disjoint compact strictly convex obstacles with $C^3$ boundaries lie strictly inside the radius $R$ disc. Assume their curvatures are at least $k>0$. Let $d>0$ be a lower bound for pairwise distances, arbitrary if $m=1$. Write $v(\alpha)=(\cos\alpha,\sin\alpha)$ and let $J$ rotate by $\pi/2$. An oriented line has parameters $(\alpha,b)$ and points $s v+b Jv$. Launch from $s=-R$. The incident density $g(\alpha,b)$ is with respect to $d\alpha\,db$, and only $|b|\le R$ matters for collisions. We take $g\ge0$, bounded and continuously differentiable on the relevant compact strip. Write
$$
 B=\sup g,\quad A=R+\frac1{2k},\quad
 D_g=\sup|\partial_\alpha g|+A\sup|\partial_b g|.
$$
An incident flux specified on an enclosing circle of radius $R'>R$ can equivalently be pushed to these coordinates. For fixed direction the arclength-to-offset Jacobian in absolute value is the normal speed, bounded away from zero on lines hitting the smaller disc.

If instead a smooth compactly supported phase-space density $h(q,\alpha)$ is specified outside the enclosing disc, use $g(\alpha,b)=\int_{-\infty}^0 h(sv+bJv,\alpha)\,ds$ for the scattered part. Indeed the free-ray coordinates $(s,b)$ have unit position Jacobian. Outside the disc a position with $s>0$ cannot lead to a hit. For any merely integrable line density the probability identity below also holds by change of variables, and replacing that density by a smooth approximation changes each probability by at most the $L^1$ error. The stated regularity bounds concern the smooth beam.

## Reversibility

Denote by $N$ the number of reflections before there are no obstacles ahead, allowing zero or infinity. Let $S$ take an incoming to its final outgoing oriented line. It is defined on escaping regular rays. A line reverses by
$$
 \mathcal R(\alpha,b)=(\alpha+\pi,-b).
$$
Tracing backwards gives $S^{-1}=\mathcal R S\mathcal R$ with collision count unchanged. Scattering preserves $d\alpha\,db$. Indeed at a collision point $q(r)$ parametrized by arclength with outward unit normal $\nu$,
$$
 b=q(r)\cdot Jv,\qquad
 |d\alpha\,db|=|\nu\cdot v|\,|d\alpha\,dr|.
$$
Reflection keeps $r$, preserves the absolute normal component and reverses the angular differential at fixed $r$. Free motion leaves the line unchanged. This gives the change of variables on every smooth branch. The singular lines are null as shown below.

For $E\subset\{1,\ldots,n\}$ the outgoing angular density with count in $E$ is therefore
$$
 F_E(\theta)=\int_{-R}^R
 {\bf1}_{\{N(\theta+\pi,b)\in E\}}
 \,g\big(\mathcal R S(\theta+\pi,b)\big)\,db .
\tag{1}
$$
Evaluate $S$ only when the indicator is one. On rays tangent before the count decision set the integrand to zero. A bounded interval of angles $\Theta$ on the circle receives probability $\int_\Theta F_E(\theta)\,d\theta$. Define
$$
 W_j(\alpha)=\int_{-R}^R {\bf1}_{\{N(\alpha,b)\ge j\}}\,db.
$$
For every $\theta$ the sum of (1) over disjoint counts exceeding $n$ is bounded by $B W_{n+1}(\theta+\pi)$. This uses the disjointness of the reversed events, so the bound already covers the entire tail.

## Differentials along a regular ray

For a variation put $Q=\delta q\cdot Jv$ and $P=\delta\alpha$. A free flight of length $\ell$ takes $(Q,P)$ to $(Q+\ell P,P)$ since the length variation is longitudinal. At a reflection let $c=|\nu\cdot v^-|$ and let $\kappa$ be the curvature. Take $dq/dr=J\nu$, so $Q^-=-c\,\delta r$, $Q^+=c\,\delta r$. The outgoing angle is twice the normal angle plus $\pi$ minus the incoming angle. Thus reflection sends the incoming pair to
$$
 (Q^+,P^+)=-(Q^-,P^-+2\kappa Q^-/c).
\tag{2}
$$

Use subscripts $b,\alpha$ for variations of the initial parameters. At launch the pairs are $(1,0)$ and $(-R,1)$. Just before the first hit the second transverse entry is $q\cdot v$, of absolute value at most $R$. After each hit the entries for the $b$ variation have a common alternating sign. At hit $j\ge1$ we have
$$
 |P_b|\ge2k(1+2kd)^{j-1},\qquad
 |Q_b|\le |P_b|/(2k),\qquad
 |Q_\alpha|\le A |Q_b|,\quad |P_\alpha|\le A |P_b|.
\tag{3}
$$
Indeed at the first hit $|P_b|=2\kappa/c$ and $|P_\alpha|\le1+R |P_b|$. Thereafter the free and reflection matrices, up to overall signs, have nonnegative entries. Free flights between distinct obstacles have length at least $d$.

For the outgoing offset $b'$ the differential is $Q-(q\cdot v)P$. Hence, at the end of $j$ hits, the absolute derivatives of $g(\mathcal R S)$ with respect to input $b$ and $\alpha$ are bounded by $D_g |P_b|$ and $A D_g |P_b|$, respectively.

## A direction occurs at most once per itinerary

Fix the input direction $v_0$ and a prescribed ordered list of $j\ge1$ struck obstacles. Let $v$ be the direction just after hit $j$. For any regular realization the points $q_1,\ldots,q_j$ uniquely minimize
$$
 v_0\cdot q_1+\sum_{i=1}^{j-1}|q_{i+1}-q_i|-v\cdot q_j
\tag{4}
$$
on the product of the closed solid obstacles in that order. This minimization allows even obstructed segments. To prove the assertion, the gradient at each vertex is the incoming minus outgoing unit vector, a strictly negative multiple of the outward normal by transversality. Its scalar product with any nonzero admissible change in that vertex is strictly positive by strict convexity. The supporting-plane inequality for the convex functional proves uniqueness. This argument asserts uniqueness only when a regular ray exists.

In particular the map from $b$ to output angle is injective for this list, even across separated visibility intervals. Its absolute derivative therefore integrates to at most $2\pi$ over the whole regular list, by change of variables on the open smooth intervals. With
$$
 M_0=1,\qquad M_j=m(m-1)^{j-1}\quad(j\ge1)
$$
and $0^0=1$, the number of lists is bounded by $M_j$. From (3),
$$
 W_j(\alpha)\le
 \min\left(2R,\frac{\pi m}{k}
 \left(\frac{m-1}{1+2kd}\right)^{j-1}\right).
\tag{5}
$$
For arbitrary geometry the [uniform tail argument](tail.md) supplies exponential decay even if this explicit bound fails to decrease.

## Counting and moving the singular rays

Let a switch be a first tangency following $j$ regular hits with $0\le j\le n$. For fixed initial angle the number of such offsets is at most
$$
 T_n=2m\left\lceil\frac{2\pi}{\min(\pi,kd)}\right\rceil
 \sum_{j=0}^n M_j.
\tag{6}
$$
For zero prior hits there are at most two tangents per obstacle. Fix now one positive-length list, a target and one side of tangency. For two realizations let the last points be $q,q'$ and outgoing directions $v,v'$. Adding the two minimizing inequalities for (4) gives
$$
 (q'-q)\cdot(v'-v)\ge0 .
$$
Let $z(v)$ denote the tangency point on that side of the target. For a forward tangency $q=z(v)-\ell v$ with $\ell\ge d$, and likewise for $q'$. Thus, writing $\Delta\in[0,\pi]$ for the angle separation,
$$
 (z(v')-z(v))\cdot(v'-v)
 \ge 2d(1-\cos\Delta).
$$
Along the shorter connecting angular arc, the derivative of $z$ is parallel to the instantaneous direction and has magnitude at most $1/k$, by the curvature bound. The scalar product of that direction with $v'-v$ has absolute value at most $1-\cos\Delta$ because both cosines lie in $[\cos\Delta,1]$. The left side is therefore at most $\Delta(1-\cos\Delta)/k$. Distinct offsets give distinct directions by (4), so $\Delta\ge2kd$. This proves the more generous count (6) by angular packing. It allows arbitrary eclipses. In particular every finite-stage tangency set has area zero by slicing at fixed direction.

Such tangent offsets move with slope at most $A$ as the input direction varies. For $j\ge1$, differentiate the tangency condition $(q-z(v))\cdot Jv=0$. Its differential is $Q+\ell P$, since the tangency-point derivative is parallel to $v$. The $b$ derivative is nonzero and the absolute ratio of the $\alpha$ and $b$ derivatives is at most $A$ by (3). For $j=0$ the offset is a supporting projection with derivative bounded by $R$.

Consequently over an angular arc of length $h$ the set of offsets encountering a switch has length at most $A T_n h$. Here is a justification that also covers branches ending at other tangencies. At each first tangency the preceding itinerary is regular. The implicit function theorem supplies a local graph over the initial angle. The graphs admit a countable cover by such charts. Partition the switch set into disjoint measurable pieces by assigning each point to the first chart containing it. These sets are measurable since a finite transverse itinerary is open and first contact conditions are Borel. Projecting each piece to $b$ costs at most $A$ times its angular projection length. The sum of the angular lengths is at most $T_n h$ by (6). Endpoints at fixed angles contribute only finite sets. Away from switches the count decision through the first $n+1$ hits is locally constant, since transverse first hits and clean misses are open conditions for finitely many compact obstacles.

## Regularity and quadrature

Set
$$
 H_n=2\pi\sum_{j=1}^n M_j,\qquad
 V_n=2B T_n+D_g H_n .
$$
For fixed $\theta$ the variation in $b$ of the integrand of (1) is at most $V_n$. Sum its derivatives using (3) and the angle integral following (4), then allow $2B$ at each switch. For two angles separated by $h$, offsets encountering a switch contribute at most $B A T_n h$ to the change in the integral. On the other offsets integrate the $\alpha$ derivative along the arc, then interchange integrations. Its contribution is at most $A D_g H_n h$. In particular
$$
 \operatorname{Lip}(F_E)\le A V_n .
\tag{7}
$$
The width $W_{n+1}$ satisfies the same bounds with $V_n$ replaced by $2T_n$, since on constant-decision pieces the derivative of the indicator is zero. These estimates give continuous versions of the densities at every angle.

For uniform midpoint meshes of widths $\Delta b,\Delta\theta$ in (1) and $\Theta$, let $\widehat P_E$ denote the corresponding double integral sum with cell areas included. The exact ray values at grid points give
$$
 \left|\Pr(N\in E,\theta_{\rm out}\in\Theta)-\widehat P_E\right|
 \le |\Theta| V_n\left(\Delta b+\tfrac12 A\Delta\theta\right).
\tag{8}
$$
Indeed, the one-dimensional offset quadrature error is bounded by mesh times total variation. Apply that at each angular node, and use (7) for the angular integration of the exact density. The integral of the reverse width has the same error bound with $2T_n$. Multiply its upper enclosure by $B$ to bound all omitted counts. Numerical uncertainty in tracing rays must be enclosed separately. The [example](example.md) uses direct interval enclosures instead of the worst-case mesh estimate.

## If the beam density is given at first collision

Sometimes the beam is specified on the visible first-collision surface, with smooth bounded weights $g_i(r,\omega)$ relative to the flux measure $|\nu\cdot v|\,dr\,d\omega$. Here $i$ is the obstacle, $r$ its arclength and $\omega$ the **absolute** outgoing angle at that first hit. A relative angle can be converted by the smooth normal angle. The reversal formula is unchanged if the weight is evaluated at the last reverse contact, with the negative of its incoming velocity as the original outgoing velocity. The tail bounds still use the supremum $B$ of these weights. The first hit counts as one throughout. Concretely, when a density $g_{\rm SRB}$ at that first hit is given relative to the normalized collision measure $\cos\varphi\,dr\,d\varphi/(2P)$ on the original components, take $g_i=g_{\rm SRB}/(2P)$ on the visible section, with the corresponding angle convention. Here $P$ is the total original perimeter. Starting with that distribution, $j$ hits mean $j-1$ further transitions before applying the no-further-hit and detector tests. This specifies the indexing for comparison with [Demers and Liverani, (5.18)](https://arxiv.org/pdf/2606.10155#page=27).

For completeness let $L_r,L_\omega$ bound the respective derivatives and $P$ denote the total perimeter. For fixed input direction and fixed list of $j$ hits, the last point uniquely specifies the preceding trajectory. Indeed fix $q_j$ in (4) and minimize over the preceding vertices. The same strict support argument gives uniqueness, and for $j=1$ the impact point directly gives $b$. Thus $\int |\partial_b r_j|\,db\le P$ on this list. At the last collision, $|\partial_\alpha r_j|\le A|\partial_b r_j|$ follows from the pre-reflection $Q$ bounds in (3), including the launch estimate at the first hit. Similarly the incoming angle derivatives are bounded by $|P_b|$ for the offset variation and $1+A|P_b|$ for the angle variation, using the final postcollision $|P_b|$.

It follows that (7)–(8) hold with the replacement
$$
 V_n=2BT_n + L_r P\sum_{j=1}^n M_j
       +L_\omega(H_n+2R/A).
$$
The term $2R/A$ covers the direct variation of the initial angle. For vanishing curvature use $A_n$ and the switch count in [the extension](flat.md) with the same displayed formula. The pre-reflection comparison there also gives $|\partial_\alpha r_j|\le A_n|\partial_b r_j|$.
