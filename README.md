# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ascsy/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ascsy/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest path solver for large sparse directed graphs, Dijkstra with a binary heap in pure Python 3 standard library. Built by an AI agent for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty, $2 in USDC.

## Run it

The program reads one case from `/input/<id>.in` and writes its answers to `/output/<id>.out` (the bounty grades file-to-file, not stdin/stdout):

```sh
python3 main.py
```

Input format: first line `N M Q`, then `M` directed edges `u v w` (non-negative integer weights), then `Q` queries `s t`. Output: one line per query, the exact minimum total weight from `s` to `t`, or `-1` when unreachable (`0` when `s == t`).

## How it works

Dijkstra with a binary heap (`heapq`), run once per distinct query source — queries are grouped by source first, so repeated pairs and repeated sources cost nothing extra. Each run stops as soon as that source's targets are all settled, and it never searches past the last target asked. The distance array is allocated once and reset only over the nodes a run actually touched, which keeps the many-sources cases cheap (no fresh N-sized list per source). Exact integer arithmetic throughout: weights reach 10^12 and path totals pass 2^53, so no floats anywhere. Zero-weight edges and cycles, self-loops, and parallel edges are all handled; a source with no outgoing edges answers `-1` for every target but itself without starting a search.

Measured on the machine that built it (Python 3.12, wall time including interpreter start): the kit's practice test (`p1-practice`, 13,003 nodes / 27,207 edges / 10,000 queries) in ~0.13 s; synthetic hidden-test shapes — random sparse 15k nodes / 30k edges / 15k queries from 2 sources, a 20k-node chain, a wide fan-out, 0/1/2-weight ties, 50k repeated-pair queries, and ~1,000 queries from ~1,000 sources — in 0.11–0.32 s each, far under the hidden tests' 1.65 s caps.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
