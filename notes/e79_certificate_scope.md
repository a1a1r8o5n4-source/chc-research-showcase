# Fixed-arc completion: exact-dual report and its scope

**Status:** Scoped historical computational result. The complete exact certificate and checker are **not shipped in this initial public portfolio**.

The recorded task fixes a particular oriented partial graph on 3d vertices, preserves its existing directed arcs, and asks if missing arcs can be added so that all vertices have exactly d outgoing arcs, the graph has no directed three-cycles or antiparallel pairs, and the **additional restriction of maximum indegree d** also holds.

For d=20, the internal research report records:

| Quantity | Recorded value |
|---|---:|
| Vertices | 60 |
| Fixed original arcs | 127 |
| Required new arcs | 1,073 |
| Candidate variables in a linear relaxation | 2,417 |
| Constraint rows | 30,006 |
| Integer-scaled dual upper bound on new arcs | 1,064.013676 |
| Required minus upper bound | 8.986324 |

The reported method finds nonnegative integer-scaled dual variables (lambda,mu) with

\[
A^{\mathsf T}\lambda+\mu\ge\mathbf 1
\]

and a strict upper bound on the number of new arcs, using weak duality. The historical standard-library, no-solver checker reportedly verified exact integer relations and rejected intentionally altered controls.

## What this result does not establish

1. The specified fixed-arc inventory and maximum-indegree restriction are additional premises, **not** properties of all hypothetical CHC counterexamples.
2. This initial public portfolio does not contain the original graph inventory, dual JSON, or full checker. It is a descriptive research summary, not a self-contained computational proof.
3. This does not rule out all d=20 CHC counterexamples, settle CHC, or establish a new foundation model's mathematical capabilities.
4. The missing bridge would need to show that every eligible hypothetical original counterexample has a valid same-graph reduction to the forbidden fixed-arc completion family. That has not been supplied.

An independent E79 reproducibility release must include the frozen source graph, exact certificate, independent checker, commands, checksums and accurate source attribution, without private operational documents.