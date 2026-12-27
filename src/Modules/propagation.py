import numpy as np
from collections.abc import Callable

def sample_input(input: tuple, rng: np.random.Generator, sample_size: int)-> list[float]:
    """
    Introduction:
        Returns sample_size random values for a single uncertain input

    Args:
        input: Specification of distribution and input parameters e.g. '[("Normal", 1, 0.5), ("Poisson", 1)]'
        rng: Random number generator e.g. 'np.random.default_rng(42)'
            sample_size: Number of samples to call

    Returns: 
        list[float]: 
            numpy.array of sample_size shape. In case of "uniform_square" is list[float,float] returned.
    
    """



    type = input[0].lower() # Sets the str input to type
    parameters = input[1:] # Makes a list of the last parameters in input

    if type == "constant":
        (const,) = parameters
        return np.full(sample_size, const, dtype=float)

    if type == "normal":
        mu, sigma = parameters
        return rng.normal(loc = mu, scale = sigma, size = sample_size)
    
    if type == "poisson":
        (lam,) = parameters
        return rng.poisson(lam = lam, size = sample_size)
    
    if type == "empirical":
        (data,) = parameters
        return rng.choice(np.array(data), size = sample_size, replace = True)

    if type == "uniform_square":
        range1, range2 = parameters
        return rng.uniform(range1, range2, size= sample_size), rng.uniform(range1, range2, size= sample_size)
    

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
