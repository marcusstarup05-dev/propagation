import numpy as np


def Monte_carlo(function: str, input: list[str, float], seed: int)-> list[float]:

    inputs = [("Constant", ), ("Normal", mu, sigma), ("Poisson", ), ("Empirical", )]