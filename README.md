# MC_package

## Why this exists
This package makes it easier to run Monte Carlo simulations in Python. Instead of keeping track of inputs with tuples or checking types inside a loop, all inputs share the same `sample(rng)` method.

## Installation
```bash
git clone https://github.com/222czl/MC_package.git
cd MC_package
conda activate <your invironment>
pip install -e .
```

## Main API
Blueprint (`RandomInput`): 

The base class for all inputs. Every input implements `sample(rng)` so they can be used the same way.

Inputs:

- `Constant(value)`: Always returns the same value.
- `Empirical(data)`: Picks a random value from a dataset.
- `Model(model)`: Calls a custom function with `rng` and returns it result.
- `Normal(mean, std)`: Draws a float from a normal distribution.
- `Uniform(low, high)`: Draws a float from a uniform distribution.
- `Poisson(lam)`: Draws an int from a Poisson distribution.

Propagation (`propagate`): Checks that `n_samples` is at least 1, samples one value from each input in every run, passes them into your function, and returns the results as a NumPy array.

## Minimal Example
```python 
import numpy as np
from MC_package import Constant, Normal, propagate

rng = np.random.default_rng(30)
inputs = [Normal(0.0, 1.0), Constant(2.0)]

results = propagate(rng, inputs, lambda a, b: a + b, n_samples=10)
print(results)