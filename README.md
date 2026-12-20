# First-to-Pass Even-Square Sum

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only, no network) reads the one
input file the grader mounts at `/input/<id>.in` — outside the container
the directories come from `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`,
falling back to `/input` and `/output` — and writes the answer to
`/output/<id>.out`.

The input is a single line of space-separated integers (1 to 500,000 of
them, each up to 1,000 digits). The answer is the sum of the squares of
the even integers only, as one decimal line: zero and negative even
integers count, odd integers are ignored, and a line with no even integer
answers `0`.

Parity is read from each token's last digit before any conversion, so
large odd integers are never parsed; only even ones go through Python's
exact `int()` arithmetic, which handles the 1,000-digit values and their
roughly 2,000-digit squares exactly. The program is deterministic: two
runs on the same input write identical bytes.

## License

MIT — see [LICENSE](LICENSE).
