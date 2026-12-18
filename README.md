# 0–1 knapsack with Gurobi

How much profit do we lose when we round a fractional knapsack solution? This experiment compares an exact integer program (IP) with a rounding heuristic on ten 50-item instances. This project was developed for the **IE 2082 Linear Optimization** class assignment at the University of Pittsburgh.

[Explore the notebook](KP.ipynb) · [View all ten results](results.csv) · [Original assignment table](IP_LP_KP_Output.csv)

## Findings

The rounded solution matched the optimum in **3 of 10** instances. The mean profit gap was **4.27%** and the largest was **8.89%** in the recorded Gurobi 12.0.1 run.

![Rounding profit gaps by seed, from 0% to 8.89%; three seeds match the integer optimum.](docs/rounding-profit-gap.svg)

The chart measures profit lost relative to the exact integer optimum, not the distance from the LP upper bound. See [results.csv](results.csv) for all ten runs.

| Seed | Capacity | LP upper bound | IP optimum | Rounded profit | Weight used after repair | Profit gap |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 672 | 10 | 47 | 45 | 41 | 8 | 8.89% |
| 993 | 10 | 63 | 63 | 63 | 10 | 0.00% |
| 306 | 16 | 69 | 69 | 63 | 13 | 8.70% |

**Why can rounding lose profit even when the LP bound equals the optimum?** For seed 306, the LP takes 75% of item 18, earning 6 units of profit for 3 units of weight. Taking the whole item raises the weight to 17. The repair step drops that item, leaving 13 units of weight and 63 units of profit. A different combination of whole items earns 69.

## Run the experiment

Use Python 3.13 and a Gurobi license that supports these small models. From the repository root, run the following commands on macOS or Linux.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python experiment.py
python -m unittest -v
```

The script regenerates [results.csv](results.csv) using the original ten seeds. The tests check the integer optima against the assignment table, verify solution bounds and feasibility, and exercise the instance file format and rounding rule.

For an interactive walkthrough, install the optional notebook dependencies in the same environment.

```bash
python -m pip install jupyterlab pandas
jupyter lab KP.ipynb
```

## Model and rounding rule

Each item has an integer profit $c_i$ and weight $a_i$ drawn from 1 through 10. The capacity $b$ ranges from 10 through 20. Selecting item $i$ sets $x_i=1$.

$$
\max_x \sum_{i=1}^{50} c_i x_i
\quad \text{subject to} \quad
\sum_{i=1}^{50} a_i x_i \le b, \quad x_i \in \{0,1\}.
$$

1. Solve the binary model to obtain the optimal feasible profit.
2. Relax each decision to $0 \le x_i \le 1$. The fractional objective gives an upper bound.
3. Keep items with $x_i > 0.5$. If overweight, remove selected items in increasing order of profit per unit weight, breaking ties by item ID.
4. Sum the profits of the remaining items. The percentage gap is $100(z_{IP}-z_{rounded})/z_{IP}$.

[experiment.py](experiment.py) runs both models using the shared [formulation](model.py). The [generator](InstanceGeneratorKP.py) and [reader](InstanceReaderKP.py) also support text files with an item count and capacity on the first line, followed by one `id weight profit` row per item.

### A revision

The original CSV preserves the submitted values. Its `objVal_LP` column reports the heuristic result. The original notebook started from the fractional objective and subtracted removed items, which could misstate the profit of the final selection. The new CSV separates `lp_bound` from `rounded_profit` and records each seed. All ten IP optima agree with the submission. The capacity-16 case originally reported 69 after rounding. The run above gives 63. When several LP solutions are optimal, the solver's choice can affect rounding.
