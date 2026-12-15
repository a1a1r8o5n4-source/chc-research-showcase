# Two fixed CHC slices: d=20 and d=21

**Evidence class:** Source-dependent mathematical corollary, **not an independent proof** of the external directed-triangle density bound. The general conjecture remains open. This note presents the graph-product transfer and its exact arithmetic, not a claim to authorship of the imported density theorem.

## Statement and cited assumption

Assume the following **external** theorem as stated in Chucheng Xiang's 2026 preprint: every finite oriented graph F with N vertices and

\[
\delta^+(F)\ge \frac{677}{2000}N
\]

contains a directed 3-cycle. This reported exact-rational result is not presented here as independently refereed or reverified. See [the original preprint](https://hexagonmath.org/2612.00396v1) and the [bounds ledger](https://teorth.github.io/optimizationproblems/constants/96a.html).

**Conditional corollary.** For d=20 and d=21, every oriented graph G on 3d vertices with \(\delta^+(G)\ge d\) contains a directed 3-cycle, assuming the imported theorem. No indegree-regularity assumption is used.

## Proof of the conditional corollary

Suppose G is triangle-free and write n=3d. Form its lexicographic square F=G[G], with vertex set V(G) x V(G) and edges

\[
(u,v)\to(u',v')\iff (u\to u'\text{ in }G)\ \text{or}\ (u=u'\text{ and }v\to v'\text{ in }G).
\]

The disjoint contributions from outer and inner fibers yield

\[
|V(F)|=n^2=9d^2,\qquad d_F^+(u,v)=n\,d_G^+(u)+d_G^+(v)\ge d(3d+1).
\]

F remains oriented and triangle-free: any three-cycle would either lie inside one fiber, project to three different vertices forming a three-cycle in G, or use precisely two fibers and require an antiparallel pair of G-arcs.

The exact inequality required to trigger the external theorem is

\[
2000d(3d+1)-677(9d^2)=d(2000-93d)>0.
\]

- d=20: F has 3,600 vertices, minimum outdegree at least 1,220, and integer margin 2,800.
- d=21: F has 3,969 vertices, minimum outdegree at least 1,344, and integer margin 987.

By the imported density theorem, F would then contain a directed triangle, a contradiction. **The conclusion is conditional on that external theorem.**

For n smaller than 3d, sources with no incoming arcs and d outgoing arcs to old vertices can pad a nontrivial instance to 3d without creating directed cycles.

## Why this construction does not close d=22

For a hypothetical exact-d-out input, the k-fold lexicographic power has outdegree density

\[
\frac{d}{3d-1}\left(1-(3d)^{-k}\right).
\]

At d=22 its limiting density is 22/65, whereas

\[
\frac{677}{2000}-\frac{22}{65}=\frac1{26000}>0.
\]

Deepening this *same equal-fiber construction* cannot cross the cited sufficient threshold in this branch. That is a limitation of the method, not a counterexample to CHC.

## Attribution and limitation

The numerical threshold belongs to Xiang, not to this project's researchers. Ali Uyar's reported 1453/4292 bound provides another externally dependent transfer (see SOURCES.md). The graph-product arithmetic is directly checkable; it does not validate the imported flag-algebra or Lean proofs. In the underlying project's historical formal records, d=20 and d=21 have not been formally promoted. General CHC, including d>=22, is unresolved.