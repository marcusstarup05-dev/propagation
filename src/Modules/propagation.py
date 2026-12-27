from collections.abc import Callable, Iterable
from typing import Any
import numpy as np


class RandomInput:

    def sample(self, rng: np.random.Generator) -> Any:


class Constant(RandomInput):

    def __init__(self, value: Any) -> None:
        self.value = value

    def sample(self, rng: np.random.Generator) -> Any:
        return self.value


class Normal:

    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)

class Empirical(RandomInput):

    def __init__(self, values: Iterable[Any]) -> None:
        self.values = list(values)



    def sample(self, rng: np.random.Generator) -> Any:
        return self.values[rng.integers(len(self.values))]


class Model(RandomInput):


    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng)



def Propagate(rng: np.random.Generator, inputs: tuple,function: Callable[...,list], sample_size: int = 10000) -> np.array:
    """
    Introduction:
        Propagate uncertainties through a function by Monte Carlo.

    Args: 
        rng: seed for the random generator e.g. 'np.random.default_rng(1)'
        inputs: Specification of distribution and input parameters e.g. '[("Normal", 1, 0.5), ("Poisson", 1)]'
        function: The specified function as an Callable e.g. 'f = lambda x, y: x * np.exp(-y)  '
        sample_size: Number of samples to call. Set to 10.000 by default 

    Returns: 
        np.array: The raw propagated values. Use e.g. '.mean(), .std()' or plot a histogram.
    """
    samples = [sample_input(input, rng, sample_size) for input in inputs] # Generates samples for every input variable
    return np.array(function(*samples)) # Evaluates the function over all input samples using the * command inside the function
