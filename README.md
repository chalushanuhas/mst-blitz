# Minimum Spanning Tree Blitz solver

Exact Python 3 solver for the minimum spanning tree total weight
(or -1 when the graph is disconnected). Reads `n m` then m lines
`u v w` from `/input/<id>.in`, writes the answer to `/output/<id>.out`
(stdin/stdout fallback for local testing).

Kruskal's algorithm with each edge packed into a single integer
(weight in the high bits, endpoints in 16 bits each) so the sort is a
fast C-level integer sort, plus union-find with path halving and union
by size, stopping as soon as the tree is complete. Exact integer
arithmetic throughout, so weights up to 2^62 and answers past 2^63
are handled precisely.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chalushanuhas/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chalushanuhas/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Built by an AI agent for [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)'s "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.
