# Moving curvature barriers on negatively curved surfaces

Let $g_0$ be any smooth metric on a closed connected orientable surface with
$-b^2\le K_0\le-a^2<0$. Use unit speed, natural logs, and identify unit
tangent and cotangent bundles by the metric in force. Write $S(g)$ for the
union in the **base** of all complete geodesics without transverse
self-intersections (including periodic simple ones). This is compact:
a transverse crossing persists under perturbation of initial data.

**Theorem.** Fix a compact invariant set $E$ of the reference unit flow
with topological entropy $h<a/2$ (also allow the empty set with $h=0$).
Let $E(g)$ denote the geodesics obtained by retaining the ideal endpoint
pairs of its lifts. Put $F(g)=S(g)\cup\pi E(g)$. For every
$0<\beta<1/2-h/a$ and every sufficiently small $r>0$ there is a smooth
$g_r=e^{2f_r}g_0$ with $f_r\to0$ in $C^1$, $K_{g_r}<0$, such that

$$\limsup_{\lambda\to\infty}\ \sup_{-\Delta_{g_r}u=\lambda u,\ \|u\|_2=1}
\int_{d_{g_r}(x,F(g_r))\le r}|u|^2\,dV_{g_r}\le 4b r^\beta.$$

The limsup runs over eigenvalues, with **metric fixed first**. The same
bound holds for the projected mass of every quantum limit. In particular
one can include any prescribed finite list of nonsimple closed classes in
addition to *all* simple geodesics, with any $\beta<1/2$. This is an
existence result in each conformal class, not a uniform rate for one metric.

## 1. The spectral input

For any smooth negatively curved surface metric $g$, put $q=\sqrt{-K_g}$.
For every semiclassical measure $\mu$ of normalized exact eigenfunctions,

$$\int q\circ\pi\,d\mu\le 2h_{\rm top}(g).\tag{1}$$

Indeed the positive unstable Riccati solution $U$ satisfies
$XU=q^2-U^2$ (base pullbacks implicit), with $U$ bounded above and away
from zero by Jacobi comparison. Invariance gives $\int X\log U=0$ by
bounded differentiation along the flow. Thus
$2\int U=\int(U+q^2/U)\ge2\int q$. Rivière, arXiv:0911.1840,
Theorem 1.1 and equation (3), gives $\int U\le2h_{KS}(\mu)$; apply the
variational principle. No componentwise entropy assertion is used.
By Manning, *Topological entropy for geodesic flows*, Ann. Math. 110
(1979), equality with volume entropy in nonpositive curvature gives
$h_{\rm top}(g)\le L b$ if $L^{-1}|v|_0\le |v|_g\le L|v|_0$:
lift balls, enlarge radius by $L$, multiply area by at most $L^2$,
and use the reference area growth bound from Bishop comparison.

## 2. A finite reference list

Fix $s>h$. For every large $T$ there are at most $C e^{2sT}$ pairs
of points $(p_i,z_i)$ upstairs, distance $2T+O(1)$ apart in $g_0$,
such that for every marked reference line $\ell$ (simple or in $E$),
with **any** origin, some simultaneous deck translate of a pair lies
within a fixed $D$ of $\ell(-T),\ell(T)$ respectively.

For $E$ take a spanning set for time $2T$ at fixed distance less than
half the injectivity radius in Sasaki metric, and lift its endpoint pairs.
The cardinality follows from the definition of entropy; continuously close
projected paths lift close once their starting lifts are aligned, by
uniqueness of short connecting arcs.

Here are details of the polynomial count needed for simple lines, following
the normal-arc idea of Birman–Series. Use a finite geodesic triangulation
for $g_0$: take a fine smooth triangulation with uniformly nondegenerate
angles and straighten short edges in convex charts (equivalently subdivide
each of finitely many smooth parametrized triangles by the regular affine
grid before straightening; in charts the edge tangent error after rescaling
is $O(1/n)$, so cyclic orders and embeddedness persist). Lifted triangles
are convex by the three bounding half-planes. A length $2T$ segment meets
$O(1+T)$ lifted triangles: a unit ball meets uniformly finitely many by
cocompactness and local finiteness, and each triangle is visited at most once.

For an embedded segment in general position discard its two incomplete
end pieces. In each triangle record the number of remaining strands for
each of the three pairs of distinct sides. Disjointness forces the endpoint
order: strands to each neighboring side form the block next to the shared
vertex, paired in order from that vertex. Mark the two unglued endpoints
by side and rank; all other endpoints across an edge match in geometric
order. Thus tracing from the marked start recovers the entire oriented
triangle walk, with only polynomially many records. For a periodic simple
line whose primitive period is at most $2T$, use instead the circular
record for one primitive circuit, mark a starting strand and orientation,
and record the number of edge crossings in the window. This also costs
only a polynomial. For degenerate incidences perturb the **triangulation**,
not the geodesic: move its finitely many vertices
slightly and rejoin by geodesics. Avoid the given finite arc or circle
at all vertices and avoid putting the two window endpoints on edges
(each excluded incidence has empty interior and is closed locally, by
varying one endpoint in a convex chart). Tangencies would imply coincident
geodesics and are excluded for long windows by the vertex condition.
The combinatorial lift is unchanged by this small isotopy; diameters and
unit-ball counts stay uniformly bounded by using the original triangles'
fixed compact enlargements. Use centers of the original first and last
lifted triangles as the pair, normalizing the first lift modulo deck moves.
This proves the list assertion, since a polynomial is absorbed by $e^{2sT}$.

## 3. Uniform tracking without a lower curvature bound on the new metric

Choose $L>1$ close to one and $0<k<a$ close to $a$, and take $s>h$
close enough to $h$ that
$$2sL/k+2\beta<1.\tag{2}$$
Consider any smooth $L$-bilipschitz metric as in §1 with $K_g\le-k^2$.
The identity upstairs induces a boundary homeomorphism by the Morse lemma
(Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature*, III.H.1.7,
and III.H.3.9; alternatively take limits of the segment version).
Both covers are proper geodesic hyperbolic spaces by upper curvature
comparison. Corresponding lines have Hausdorff distance at most $R$ in
$g$, uniformly: apply Morse in the **reference** cover to the unit $g$-line,
an $(L,0)$ quasi-geodesic, then multiply by $L$. This also gives continuity
of the endpoint marking and compactness downstairs of $E(g)$: for lines
through a compact fundamental region choose reference origins within $R$,
pass to convergent initial data upstairs and use the same bounded-distance
criterion on the limits. The equivariant boundary homeomorphism preserves
alternation of four endpoints on the circle. Distinct lines cross exactly
when endpoints alternate, by separation and uniqueness of geodesics
(rays sharing an endpoint cannot cross transversely and remain asymptotic).
Applying this to deck translates identifies the simple families in both
directions.

For each list pair draw the $g$-segment between the **fixed** points and
let $A(g)$ be the union of their projections. For any point $x$ on a
marked lifted $g$-line choose the reference origin within $R$. The two
reference points at $\pm T$ project orthogonally to opposite sides of $x$
on the new line, at distances at least $T/L-2R$ for large $T$: the
projection is continuous, tends to the respective ends, and the same
lower bound with $|t|$ holds for every $|t|\ge T$. Thus the list endpoints
are within $B=R+LD$ of points on opposite sides at those distances.

Vary each of these two on-line points to its list endpoint at constant
speed at most $B$ over $[0,1]$ and join by geodesic segments. Follow $x$
on this variation with zero tangential velocity. Explicitly, with arclength
coordinate $u$ from the first endpoint, the tangential variation at fixed
$u$ is constant along the segment (differentiate unit speed); solve
$u'=-\langle p',\dot\gamma(0)\rangle$ where $p$ is the moving start.
The remaining length has derivative $\langle z',\dot\gamma(\mathrm{end})\rangle$
by first variation. Both endpoint distances therefore stay at least
$m=T/L-2R-B>0$. The scalar normal Jacobi field on a segment of length
$l$ has endpoint magnitudes at most $B$, so is bounded in absolute value by
$$B(e^{-ku}+e^{-k(l-u)}).$$
Indeed this positive barrier has $(\partial_u^2+K_g)$ applied to it
nonpositive; apply the interval maximum principle to both signs.
Integration in the variation parameter proves
$$F(g)\subset\{d_g(\cdot,A(g))\le 2B e^{-km}\}.$$
Take $T=(L/k)\log(1/r)+C_0$ with a fixed sufficiently large $C_0$
so this error is at most $r$. All choices are uniform in $g$.

## 4. Closing the moving-target equation

Use a maximal $r$-separated reference net $y_j$ downstairs. Take smooth
bumps $0\le\psi_j\le1$ equal to one on the reference $r$-balls and zero
outside $2r$ (radial cutoffs below the injectivity radius). For weights
$w_j\in[0,1]$ set $P_w=1-\prod_j(1-w_j\psi_j)$. Restrict to the compact
convex polytope
$$\sum w_j\le C_1 e^{2sT}(1+T)/r.$$
For any admissible metric from §3 the number of net points within
$(2L+2)r$ in reference distance of $A(g)$ is bounded by this right side:
each segment has reference length at most $L^2(2T+O(1))$, split into
pieces of length $\le r$ and pack disjoint $r/2$-balls using the uniform
quadratic small-ball bounds of $g_0$. Fix $C_1$ accordingly before solving.

**Gradient control needs local packing**, not just total area. To enforce
it, intersect the polytope with the following linear constraints for every
reference ball $B_0(x,\rho)$, $r\le\rho\le 2\operatorname{diam}_0 M+1$:
$$\sum_{y_j\in B_0(x,\rho)}w_j\le C_2 e^{2sT}(1+T)\rho/r.$$
These also hold for the indicated near-segment net points. Indeed divide
each lifted segment into $O(1+T)$ pieces of reference length at most
$\operatorname{inj}_0/4$. For small $\rho$ with
$\rho+(2L+2)r<\operatorname{inj}_0/4$, each piece meets at most one lift
of the enlarged ball (centers separated by at least $2\operatorname{inj}_0$).
Between first and last hits its reference length is at most
$2L^2(\rho+(2L+2)r)$ by upstairs minimization. Pack as before. For larger
$\rho$ use the total count with a fixed enlarged constant. Thus $C_2$ is
independent of $r$ and $g$. The domain remains compact convex and contains
zero; there are only finitely many distinct subsets of net indices.

Solve with zero reference mean and $\Delta=\mathrm{div}\,\nabla$:
$$\Delta_0 f_w=r^{-2\beta}(P_w-\overline{P_w}),\qquad g_w=e^{2f_w}g_0.$$
The inverse exists by compact elliptic theory and depends continuously in
all smooth norms on the finite weights for fixed $r$. Write
$N=e^{2sT}(1+T)$. Since $P_w\le\sum w_j\psi_j$, its integral on any
reference ball of radius $\rho\ge r$ is $\le C N r\rho$ (use the
constraints at $\rho+2r$, or the total bound). In particular its mean is
$O(Nr)$. The mean-zero Green kernel and its first spatial derivative are
bounded in absolute value by $C/d_0(x,y)$: in isothermal charts subtract
the cutoff planar logarithmic fundamental solution, leaving a smooth
Poisson source uniformly bounded in smooth norms on smaller chart families;
the mean normalization adds a bounded constant. By symmetry differentiate
in the field variable. Integrating over $d_0<r$ costs $O(r)$ since
$P_w\le1$; each dyadic annulus out to the diameter costs $O(Nr)$.
Consequently, uniformly on the polytope,
$$\|f_w\|_{C^1}\le C r^{1-2\beta-2sL/k}(1+|\log r|)^2=o(1).$$
Also $r^{-2\beta}\overline{P_w}=o(1)$. Thus all $g_w$ satisfy §3 for
small $r$: bilipschitz control follows from the sup norm and
$$-K_{g_w}=e^{-2f_w}(-K_0+r^{-2\beta}(P_w-\overline{P_w}))\ge k^2.$$

Map $w$ to weights $\eta(d_0(y_j,A(g_w))/r)$, where $\eta$ is continuous,
one through $2L+1$, zero from $2L+2$ onward, and between zero and one.
This is a self-map by both packing estimates and is continuous: fixed
upstairs endpoints have unique joining segments depending smoothly locally
on parameters by absence of conjugate points and the inverse function
theorem. Apply Brouwer in the finite-dimensional compact convex domain.
At a fixed point, every point of the closed $r$-tube of $F(g_w)$ lies
within $2Lr$ in reference distance of $A(g_w)$, hence within $r$ of a
net point with weight one. There $P_w=1$, so $q\ge r^{-\beta}/L$ for
small $r$ since the mean correction is smaller than $a^2$. Equation (1)
now gives tube mass $\le2L^2 b r^\beta\le4b r^\beta$ (choose $L<\sqrt2$).
If the eigenfunction bound failed, take a violating sequence, extract a
semiclassical limit by compactness, and apply the closed-set Portmanteau
inequality to its base marginal. This proves the theorem.

## 5. Scale check

The exponent $1/2$ for the **curvature barrier construction** is a natural
endpoint, not a claim of spectral optimality. If a sequence of conformal
metrics tends to $g_0$ in $C^1$, then on any shrinking tube of radius $r$
around a simple closed geodesic of a fixed primitive class one cannot have
$-K_g\ge c/r$ throughout for fixed $c>0$. Indeed take a short lifted
subarc of fixed $g$-length below a uniform injectivity bound (systole
comparison and no conjugate points). Place disjoint reference balls of
radius $r/8$ along it at $g$-spacing $r$, using $L<2$; they lie in the
tube and number $\gtrsim1/r$. On each, $\Delta_0 f=e^{2f}(-K_g)+K_0$
is at least $c/(2r)$ eventually. Integration on even one such ball and
the divergence theorem contradict $\|\nabla_0 f\|_\infty=o(1)$ by the
uniform area/perimeter ratio $\gtrsim r$. No such restriction on actual
quantum masses is inferred.
