"""Shared Gurobi formulation for the binary problem and its relaxation."""

from pathlib import Path

import gurobipy as gp
from gurobipy import GRB


class KnapsackModel:
    def __init__(self, instance, capacity, items):
        self.instance = Path(instance).stem
        self.capacity = capacity
        self.items = items

    def create_model(self):
        model = gp.Model(f"{self.prefix}_{self.instance}")
        model.Params.OutputFlag = 0
        x = model.addVars(self.items.keys(), lb=0, ub=1, vtype=self.kind, name="x")
        model.setObjective(
            gp.quicksum(item["profit"] * x[i] for i, item in self.items.items()),
            GRB.MAXIMIZE,
        )
        model.addConstr(
            gp.quicksum(item["weight"] * x[i] for i, item in self.items.items())
            <= self.capacity,
            name="capacity",
        )
        model.update()
        return model

    def solve(self, path=None, *, start=None):
        """Optimize and optionally export the model and solution."""
        model = self.create_model()
        if start is not None:
            model.read(str(start))
        model.optimize()
        if model.Status != GRB.OPTIMAL:
            raise RuntimeError(f"{model.ModelName}: Gurobi status {model.Status}")
        if path is not None:
            for ext in ("mps", "lp", "sol", "json"):
                folder = Path(path) / ext
                folder.mkdir(parents=True, exist_ok=True)
                model.write(str(folder / f"{self.instance}.{ext}"))
        return model

    def load(self, path):
        return self.solve(start=Path(path) / "sol" / f"{self.instance}.sol")
