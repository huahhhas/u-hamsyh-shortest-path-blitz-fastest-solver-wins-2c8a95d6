[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/huahhhas/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/huahhhas/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

A make.fun bounty entry for "Shortest Path Blitz: Fastest Solver Wins" ($2).

`main.py` is a Python 3.13 program (stdlib only, no network). For each test case it reads the single case file from `/input/<id>.in` and writes its answers to `/output/<id>.out`.

The input's first line holds N, M and Q; then M lines `u v w` (a directed edge from u to v of weight w); then Q lines `s t` (a query). For every query it writes one line: the exact minimum total weight of a directed path from s to t, or -1 when t cannot be reached from s.

How it stays fast:

- All integers are parsed at once from the raw bytes.
- Dijkstra (binary heap, exact Python integers — no floats) runs once per distinct query source, and stops as soon as every target asked from that source is settled.
- Queries are grouped by source; repeated `(s, t)` pairs are answered from one run.
- Timestamped distance/seen arrays avoid re-initialising O(N) state per source.

Edge cases handled: 0-weight edges and cycles, parallel edges (the lightest wins), self-loops, `s == t` (answer 0), and unreachable targets (answer -1).
