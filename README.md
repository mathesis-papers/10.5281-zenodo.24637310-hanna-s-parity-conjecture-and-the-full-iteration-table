# Hanna's parity conjecture and the full iteration table

**Authors:** Haobo Ma, Wenlin Zhang

We prove Paul D. Hanna's conjecture in the signed 19 May 2026 comment of OEIS A177775 (revision 10, line 6 of the sequence record): the ordinary coefficient of degree n ≥ 1 is odd exactly when n is a power of two, because the defining constraint forces the reduction modulo two to be the series supported on powers of two. Composing this series gives a binary criterion for every entry of Hanna's iteration table and proves the companion evenness assertion in A395842.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24637311](https://doi.org/10.5281/zenodo.24637311)
- Concept DOI: [https://doi.org/10.5281/zenodo.24637310](https://doi.org/10.5281/zenodo.24637310)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a177775-ordinary-coefficient-parity](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a177775-ordinary-coefficient-parity?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hanna's parity conjecture and the full iteration table. Mathesis, version 2. https://doi.org/10.5281/zenodo.24637311

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S1/Recurrence/Parity/DiagonalOrdinaryParity.lean#L17) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S1/Recurrence/Parity/DiagonalOrdinaryParity.lean#L17) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S1/Recurrence/Parity/DiagonalOrdinaryParity.lean#L17) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
