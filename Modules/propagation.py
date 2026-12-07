
import numpy as np


def Monte_carlo(input: tuple, rng: np.random.Generator, sample_size: int)-> list[float]:


    #inputs = [("Constant", const), ("Normal", mu, sigma), ("Poisson", lam), ("Empirical", data)]

    type = input[0]
    parameters = input[1:]

    if type[0] == "Constant":
        return parameters
    
    

print(Monte_carlo(["Constant", 1]))