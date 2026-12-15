# Directed-Triangle CHC: Reproducible Research Portfolio

**Public research showcase (2026-12-15)** — independent, AI-assisted mathematical research in directed graph theory. Prepared to show the scientific research question, precise assumptions, attributed source dependencies, and a runnable finite calibration example. This is **not** a proof of the general Caccetta–Häggkvist conjecture (CHC), a peer-reviewed article, or a claim that an LLM is a mathematical proof oracle.

## The real mathematical target

For an integer \(d\ge 1\), does every loopless oriented graph on \(3d\) vertices with minimum out-degree at least \(d\) contain a directed 3-cycle? The long-term project studies the unresolved cases and carefully separates genuine universal statements from examples, externally cited premises, conditional arguments, and computational certificates.

An *oriented graph* here has no self-loops and no pairs of opposite arcs. The general directed-triangle case of CHC remains open.

## What can be examined in this repository?

| Research item | What it establishes (with the stated premises) | Review status |
|---|---|---|
| [Fixed slices \(d=20,21\)](notes/conditional_d20_d21.md) | A direct lexicographic-square deduction for all \(3d\)-vertex oriented graphs in these two fixed slices, **conditional on an external 2026 density-threshold theorem**. This is not an independent new proof of the external bound. | Transparent integer arithmetic; external source is a not-yet-refereed preprint. |
| [The \(K_4\)-free structural case](notes/k4_free_signed_triangle.md) | An analytic argument: exact-\(d\)-out, \(3d\)-vertex, underlying-\(K_4\)-free oriented graphs have a directed triangle. The extremal step is classical Turán theory. | Complete written argument with stated dependencies; no external mathematical peer review here. |
| [Constrained fixed-arc certificate](notes/e79_certificate_scope.md) | Documents a historically checked exact dual *for one specified partial graph* under an additional maximum-indegree restriction. | This repository does **not** yet carry its full certificate and verifier. Treat it as a scoped research report, not a publicly reproducible proof. |
| [Eight-vertex evidence/observation example](demo/PROBLEM.md) | Two finite graphs share all named single- and pair-relay counts but differ on the existence of a triangle-safe extra arc. A deterministic standard-library Python verifier checks this. | **Reproducible within this repository**; not a CHC counterexample or a model benchmark result. |

**Why these different levels?** An internal research artifact, a local exact certificate, an analytic conditional deduction, a peer-reviewed theorem, and a complete resolution of CHC are different evidence classes. A good portfolio must preserve those distinctions rather than maximize the number of declared successes.

## Quick reproducibility check

Requires **Python 3** with no third-party dependencies:

```bash
python demo/verifier.py
python demo/check_tripartite.py
```

The first command checks the two eight-vertex graphs by separately counting directed 3-cycles and two-step return paths, verifies the same coarse observations, and runs negative controls. The second verifies the signed triangle-count identity and sharp cyclic examples for small values of \(d\); it **does not replace the all-\(d\) analytic proof** in the note.

For a blinded reasoning test, supply **only** [`demo/PROBLEM.md`](demo/PROBLEM.md) to the solver; keep `demo/gold/cases.json` and `demo/verifier.py` with the referee until the answer is fixed. Publishing the referee data is compatible with reproducibility but not with claiming this publicly visible example is a fresh blind holdout.

## What is still unknown?

- The full CHC parent claim remains unresolved.
- No independent mathematical referee has certified the research notes in this release.
- The candidate model's ability to discover new valid lemmas rather than just restate known arguments has **not** been demonstrated by this repository.
- A detailed machine-readable dual certificate for E79 is not distributed with this initial public showcase; do not describe it as publicly replayed.

## Provenance and non-included material

The mathematical scope was checked against source research records dated 2026-10-23, 2026-11-06, and 2026-12-05. The eight-vertex pair was taken from a 2026-12-05 calibration notebook; it does **not** satisfy the full CHC \(n=3d\), minimum-outdegree-\(d\) hypotheses. Full raw internal research logs, private operational prompts, cloud access details, account tokens, and internal control systems are not included.

External mathematical work is credited with direct links in [`SOURCES.md`](SOURCES.md). No third-party paper or source code has been copied into this repository.

## Funding / research-use scope

This public portfolio is intended only to let a potential grant reviewer examine existing research reasoning and the reproducibility approach. It is **not** an application submission, funding award, proof of institutional affiliation, peer-reviewed publication, or request for special/private model access.

**License:** No reuse license has been selected by the repository owner in this candidate. Public visibility is not a grant of additional reuse permissions.