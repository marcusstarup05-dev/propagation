# Header

## Why this exists
Working out how measurement uncertainties affect a calculated result can be tedious, especially for non-linear formulas or non-normal inputs. This package does it numerically with Monte Carlo sampling: describe each input as a random variable, supply your formula, and get back the sampled results. You can add new kinds of input without editing the package.


## Installation
You need Python 3.10 or newer. Clone the repository, activate your conda environment and install with `pip install -e ` in your conda inviourment:

## Main API

### `RandomInput`
The blueprint for all inputs. An input must have a `sample(rng)` method that takes a NumPy random generator and returns one value.

### Input types
 
- `Constant(value)`: always returns `value`.
- `Empirical(values)`: returns one of `values`, drawn at random.
- `Model(model)`: returns the result of `model(rng)`, for any function you write.
- `Normal(mean, std)`: returns a draw from a normal distribution.

### `Propagate(rng, inputs, function, sample_size=10000)`
Samples every input `sample_size` times, calls `function` on each set of values and returns the results as an array.

## Minimal Example
 
```python
import numpy as np
from yourpackage.propagation import Constant, Empirical, Model, Normal, Propagate
 
rng = np.random.default_rng(1)  
 
# Range of a projectile: R = v^2 * sin(2 * theta) / g
inputs = [
    Normal(10.0, 0.5),                                # speed v [m/s]
    Model(lambda rng: rng.uniform(0.70, 0.85)),        # angle theta [rad]
    Constant(9.82),                                    # g [m/s^2]
]
 
result = Propagate(rng, inputs, lambda v, theta, g: v**2 * np.sin(2 * theta) / g)
print(f"R = {result.mean()} +/- {result.std()} m")
 
# Inputs can also be drawn from observed data
masses = Empirical([1.02, 0.98, 1.01, 0.99])
energy = Propagate(rng, [masses, Normal(10.0, 0.5)], lambda m, v: 0.5 * m * v**2)
print(f"E = {energy.mean()} +/- {energy.std()} J")
```