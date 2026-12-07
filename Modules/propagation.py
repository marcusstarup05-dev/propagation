import numpy as np

def Monte_carlo(input: tuple, rng: np.random.Generator, sample_size: int)-> list[float]:


    #inputs = [("Constant", const), ("Normal", mu, sigma), ("Poisson", lam), ("Empirical", data)]

    type = input[0]
    parameters = input[1:]

    if type[0] == "Constant":
        return parameters

    if type[0] == "Normal":
        mu, sigma = parameters
        return rng.normal(loc = mu, scale = sigma, size = sample_size)
    
    if type[0] == "Poisson":
        lam = parameters
        return rng.poisson(lam = lam, size = sample_size)
    
    if type[0] == "Empirical":
        data = parameters
        return rng.choice(np.array[data], size = sample_size, replace = True)
    

