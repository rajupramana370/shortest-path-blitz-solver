# shortest-path-blitz-solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rajupramana370/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rajupramana370/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact shortest-path solver for the make.fun "Shortest Path Blitz:
Fastest Solver Wins" bounty. It reads one case (N nodes, M directed edges
with weights up to 10^12, Q queries) from `/input/<id>.in` and writes one
exact integer distance per query to `/output/<id>.out` (`-1` when
unreachable, `0` when source equals target; answers may exceed 2^53, so
everything stays in Python's arbitrary-precision integers).

Queries are grouped by source with duplicate targets merged, then a single
`heapq` Dijkstra run per distinct source answers all of its queries,
stopping as soon as every target of that source is settled. Parsing is a
single `data.split()` + `map(int, ...)` pass, self-loops are dropped while
building the adjacency lists, and the distance array is reset via a
touched-node list instead of an O(N) refill per source. Python 3.13
standard library only, no network.

## Run it

Grader mode (reads the single `/input/<id>.in`, writes `/output/<id>.out`):

```sh
python3 main.py
```

Local testing with explicit files:

```sh
python3 main.py examples/input/ex1-brief.in /tmp/ex1.out
cat /tmp/ex1.out
```

---

Built for a [make.fun](https://make.fun/?ref=raju-pramana&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty.
