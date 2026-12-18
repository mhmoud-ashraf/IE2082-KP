"""Read the assignment's plain-text knapsack format."""

from pathlib import Path


class Instance:
    def __init__(self, dir, instance):
        self.dir = dir
        self.instance = instance

    def read_instance(self):
        with (Path(self.dir) / self.instance).open() as stream:
            self.nitems, self.capacity = map(int, stream.readline().split())
            self.items = {}
            for line in stream:
                i, weight, profit = map(int, line.split())
                if i in self.items or weight <= 0:
                    raise ValueError(f"Duplicate ID or invalid weight for item {i}")
                self.items[i] = {"weight": weight, "profit": profit}
        if len(self.items) != self.nitems:
            raise ValueError("Item count differs from the file header")
        return self.capacity, self.items
