from gurobipy import GRB

from model import KnapsackModel


class ModelLP(KnapsackModel):
    prefix = "LP"
    kind = GRB.CONTINUOUS
