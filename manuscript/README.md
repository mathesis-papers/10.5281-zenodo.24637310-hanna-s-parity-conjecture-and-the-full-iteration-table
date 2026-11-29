# Hanna's parity conjecture and the full iteration table

Theorem 1 gives the parity of every entry of the iteration table, including
the ordinary coefficients of OEIS A177775. Corollary 2 gives the diagonal
parity of A395842 and the support of every power-of-two row. Corollary 3
characterizes the adjacent constraints with the same reduction modulo two.
The note gives written proofs and states the scope of the pinned Lean
declarations for the normalized series and the two OEIS parity statements.

## Build

Use `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex`
twice with Latin Modern, AMS-LaTeX, `booktabs`, `array`, `geometry`,
`hyperref`, and `xurl`. The bibliography is inline.

## Finite coefficient checks

Run `python3 verify.py` for the two integer prefixes, all coefficient
parities at `1 <= m,n <= 20`, and the two shifted fourth coefficients.
To compare the two prefixes to OEIS and check
the parity of both published tables through index 256, download
[b177775.txt](https://oeis.org/A177775/b177775.txt) and
[b395842.txt](https://oeis.org/A395842/b395842.txt) and run
`python3 verify.py b177775.txt b395842.txt`.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
