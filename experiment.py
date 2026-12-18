"""Compare exact, fractional and rounded solutions on the ten course instances."""

import csv
from pathlib import Path

from InstanceGeneratorKP import Instance
from IPModelKP import ModelIP
from LPModelKP import ModelLP

# Original notebook: numpy.random.RandomState(0).choice(1000, 10, replace=False)
SEEDS = (993, 859, 298, 553, 672, 971, 27, 231, 306, 706)


def round_and_repair(items, capacity, values):
    """Round halves down, then discard low-density items until feasible."""
    selected = [i for i in items if values[i] > 0.5]
    weight = sum(items[i]["weight"] for i in selected)
    selected.sort(key=lambda i: (items[i]["profit"] / items[i]["weight"], i))
    for index, i in enumerate(selected):
        if weight <= capacity:
            return selected[index:]
        weight -= items[i]["weight"]
    return []


def compare(seed):
    capacity, items = Instance(50, seed).create_instance()
    name = f"instance_50_{seed}.txt"
    with ModelIP(name, capacity, items).solve() as ip:
        optimum = round(ip.ObjVal)
        ip_weight = sum(v["weight"] for i, v in items.items()
                        if ip.getVarByName(f"x[{i}]").X > 0.5)
    with ModelLP(name, capacity, items).solve() as lp:
        bound = lp.ObjVal
        values = {i: lp.getVarByName(f"x[{i}]").X for i in items}
    kept = round_and_repair(items, capacity, values)
    profit = sum(items[i]["profit"] for i in kept)
    weight = sum(items[i]["weight"] for i in kept)
    return dict(seed=seed, capacity=capacity, ip_profit=optimum, ip_weight=ip_weight,
                lp_bound=round(bound, 6), rounded_profit=profit, rounded_weight=weight,
                gap_pct=round(100 * (optimum - profit) / optimum, 2))


def run():
    return sorted(map(compare, SEEDS), key=lambda r: (r["capacity"], r["ip_profit"]))


if __name__ == "__main__":
    rows = run()
    target = Path("results.csv")
    with target.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} instances to {target}")
