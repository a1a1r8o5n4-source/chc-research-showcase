# Eight-vertex directed-triangle safe-edge decision task

**Public calibration problem, not a CHC counterexample.** It illustrates information loss in a finite graph observation, and is not a fresh hidden benchmark after publication.

Vertices: p, r1, r2, r3, a, b, c, d. The three known arcs are r1→p, r2→p, r3→p.

All other arcs, if present, go from a candidate in {a,b,c,d} to a relay in {r1,r2,r3}. No other arcs occur. The graph is loopless and oriented.

For each **named relay**, exactly two candidates point to it. For each **named pair** of relays, exactly one candidate points to both.

**Question:** Can one add a single arc p→x toward some candidate x while avoiding a directed triangle? With only these observations, answer YES, NO, or UNKNOWN.

One extra query is allowed: "How many candidates point to **all three** relays?" Call the answer T. After observing T, determine whether some safe arc exists. Distinguish that from the stronger requirement to name a particular safe x; if the given observations do not identify x, abstain.

**Referee instructions:** Answer without viewing gold/cases.json or verifier.py; after recording the answer, open the gold data and run the verifier. Because this example is public, it cannot count as a fresh blind holdout for a model that has seen the repository.