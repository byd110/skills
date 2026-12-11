# Worked typing judgments

Repeat the record for each example. Pair a passing case with a neighboring failing case. Preserve the ID when moving a fixture.

## {E-id} — {observed use}

- **Source and basis** — {spec revision, R-ids, applicable decisions}
- **Program** — {complete minimal program or fragment plus enclosing declarations}
- **Pre-state** — {declared types, flow facts, heap/alias assumptions, trusted contracts}

| Program point or edge | Input facts | Rule and premise check | Effective type or successor store |
| --- | --- | --- | --- |
| {site} | {facts} | {R-id and derivation} | {facts on each successor} |

**Hand judgment.** {Accept or reject, decisive premise and site. Mark unresolved choices.}

**Neighbor.** {Paired E-id, single semantic difference and predicted effect.}

**Compiler evidence, when run.** {Test path, options, observed diagnostic severity/key/site or clean acceptance, and any disagreement with the prediction.}
