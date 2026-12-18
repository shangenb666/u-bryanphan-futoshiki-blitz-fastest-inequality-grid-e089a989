# Futoshiki Blitz Solver

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) [![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/shangenb666/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) [![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/shangenb666/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Approach: each cell carries a bitmask of candidate values (bit v-1 = value v). Propagation alternates two rules to a fixpoint — singleton elimination across row/column peers, and inequality bounds pruning (for a < b, a loses every value ≥ max(b) and b loses every value ≤ min(a), via precomputed bound masks). Search branches on the minimum-remaining-values cell, so uniquely-solvable grids of N=4..8 collapse with almost no backtracking.

Parameters: N = 4..8; batch input T puzzles; givens 0 = empty; K inequality constraints `r1 c1 r2 c2` meaning grid[r1][c1] < grid[r2][c2]; output N space-separated lines per puzzle, grids back to back with no blank lines.

Run: `python3 main.py` — reads stdin, or every `/input/<id>.in` file and writes `/output/<id>.out` when batch inputs are present.

Verified against the published sample (4x4, K=6) and a generated 8x8 batch.

License: MIT (see LICENSE).
