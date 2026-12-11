[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/durov001/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/durov001/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# KNAPSACK BLITZ — exact 0/1 solver, 4-method dispatch, least CPU time

An entry for the [make.fun competition "0/1 Knapsack Blitz: Fastest Solver Wins"](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) (u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` (Python 3.13, standard library only) reads a batch of 0/1 knapsack
cases from `/input/<id>.in` and writes one exact optimal value per case to
`/output/<id>.out`. Per case it picks the cheapest exact method the case's
bound allows: all-items-fit sum, DP over capacities (`n*W <= 2,000,000`),
DP over values (`n*total_value <= 2,000,000`), meet-in-the-middle
(`n <= 30`), with a Pareto-frontier fallback. Both DP loops use
list-comprehension updates over C-level `zip`/`map` for speed.
