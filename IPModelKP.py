from gurobipy import GRB

from model import KnapsackModel


class ModelIP(KnapsackModel):
    prefix = "IP"
    kind = GRB.BINARY
