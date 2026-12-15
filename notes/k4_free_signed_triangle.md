# A K4-free structural subfamily: directed 3-cycles via Turán equality

**Evidence class:** Scoped analytic argument based on classical Turán extremal equality. Independent external mathematical review and originality assessment have not been completed.

## Proposition

Let d>=1. Let H be a loopless oriented graph on 3d vertices with every vertex having outdegree exactly d. If its underlying undirected graph U(H) is K4-free, H contains a directed three-cycle. In fact,

\[
T(H)\ge\frac{d^3+3d\epsilon_d}{4},\qquad \epsilon_d=\begin{cases}0,&d\text{ even},\\1,&d\text{ odd}.\end{cases}
\]

This bound is attained by explicit orientations of the extremal tripartite graph.

## Proof

Because H is oriented and each of its 3d vertices has d outgoing arcs, the underlying graph has exactly 3d² edges. The K4-free Turán bound gives

\[
e(U(H))\le(3d)^2/3=3d^2,
\]

with equality only at balanced complete tripartite K_{d,d,d}. Thus U(H)=K_{d,d,d}, with three original vertex parts X,Y,Z of size d. No indegree-regularity was assumed; in this underlying graph the indegrees must also equal d.

Assign +1/-1 signs to genuine arcs between consecutive part pairs:

- x_ab=+1 for a→b and -1 for b→a (a in X, b in Y);
- y_bc=+1 for b→c and -1 for c→b (b in Y, c in Z);
- z_ca=+1 for c→a and -1 for a→c (c in Z, a in X).

For each triple (a,b,c) spanning the parts, the directed-triangle indicator is exactly

\[
I_{abc}=\frac{1+x_{ab}y_{bc}+y_{bc}z_{ca}+z_{ca}x_{ab}}4.
\]

Its value is 1 if the three signs coincide and 0 for every other sign pattern.

Exact d-outdegree balance forces

\[
\sum_b x_{ab}=\sum_c z_{ca},\quad
\sum_a x_{ab}=\sum_c y_{bc},\quad
\sum_b y_{bc}=\sum_a z_{ca}.
\]

Summing the triangle indicators over the d³ triples gives

\[
4T(H)=d^3+
\sum_{b\in Y}\left(\sum_{a\in X}x_{ab}\right)^2+
\sum_{c\in Z}\left(\sum_{b\in Y}y_{bc}\right)^2+
\sum_{a\in X}\left(\sum_{b\in Y}x_{ab}\right)^2.
\]

Each inner sum contains d signs, hence its square is at least 0 for even d and at least 1 for odd d. Therefore 4T(H)>=d³+3dε_d>0.

To attain equality, index each part by Z/dZ. For every consecutive pair X→Y, Y→Z, Z→X, orient index i toward j if (j−i mod d) belongs to {0,...,k−1}, and otherwise reverse it; choose k=floor(d/2) if d is even, k=(d+1)/2 if d is odd. Row and column sign sums become 0 (even) or 1 (odd), so the bound is sharp *within this extremal family*.

## Return to CHC and remaining gap

For a hypothetical triangle-free oriented G with minout>=d on 3d vertices, delete genuine surplus outgoing arcs to obtain exact-d-out H without creating a three-cycle. If U(H) were K4-free, the proposition would be contradicted. Therefore any hypothetical such H has an underlying K4; its orientation must be a **transitive tournament** because it is triangle-free.

This is a necessary structural witness, **not** a proof that the remaining K4-bearing family is empty. The first unresolved arrow is why a transitive K4 would force a contradiction or enable a legal reduction.

The standard-library script at ../demo/check_tripartite.py checks finite examples only; the universal argument is the analytic identity above. Turán's theorem is externally credited in SOURCES.md. Academic originality is unknown.