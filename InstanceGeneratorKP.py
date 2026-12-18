"""Generate the seeded knapsack instances used in the assignment."""

import random
from pathlib import Path


class Instance:
    def __init__(self, nitems, seed=42):
        self.nitems = nitems
        self.seed = seed

    def create_instance(self, max_weight=10, max_profit=10, min_capacity=10, max_capacity=20):
        rng = random.Random(int(self.seed))
        capacity = rng.randint(min_capacity, max_capacity)
        items = {
            i: {"weight": rng.randint(1, max_weight), "profit": rng.randint(1, max_profit)}
            for i in range(1, self.nitems + 1)
        }
        return capacity, items

    def write_instance(self, path):
        capacity, items = self.create_instance()
        folder = Path(path)
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / f"instance_{self.nitems}_{self.seed}.txt"
        with target.open("w") as stream:
            print(self.nitems, capacity, file=stream)
            for i, item in items.items():
                print(i, item["weight"], item["profit"], file=stream)
        self.read_me_file(folder)
        return target

    def read_me_file(self, path):
        (Path(path) / "read me.txt").write_text(
            "Line 1: n_items capacity\nRemaining lines: item weight profit\n"
        )
