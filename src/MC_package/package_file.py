import numpy as np
from collections.abc import Callable
from typing import Any


class RandomInput:
    """blue print for random input variables"""
    def sample(self, rng: np.random.Generator) -> Any:
        """draws a sample using the given random number generator"""
        ...


class Constant(RandomInput):
    """input that always returns the same value"""

    def __init__(self, value: Any) -> None:
        """stores the constant value"""
        self.value = value
        
    def sample(self, rng: np.random.Generator) -> Any:
        """returns the stored constant value"""
        return self.value


class Empirical(RandomInput):
    """input that draws random observations (with replacement) from a dataset"""

    def __init__(self, data: list[Any] | tuple[Any, ...] | set[Any]) -> None:
        """stores observations as a list"""
        self.data = list(data)

    def sample(self, rng: np.random.Generator) -> Any:
        """draws one observation randomly from the stored dataset"""
        return rng.choice(self.data)


class Uniform(RandomInput):
    """input drawn from a uniform distribution"""

    def __init__(self, low: float, high: float) -> None:
        """stores lower and upper bounds"""
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        """draws a sample from uniform distribution"""
        return float(rng.uniform(self.low, self.high))


class Poisson(RandomInput):
    """input drawn from a poisson distribution"""

    def __init__(self, lam: float) -> None:
        """stores the rate parameter"""
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        """draws a sample from poisson distribution"""
        return int(rng.poisson(self.lam))


class Normal(RandomInput):
    """input drawn from a normal distribution"""
    def __init__(self, mean: float, std: float) -> None:
        """stores mean and standard deviation"""
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """draws a sample from the normal distribution"""
        return float(rng.normal(self.mean, self.std))


class Model(RandomInput):
    """input using a function that takes an rng and returns a value"""

    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        """stores the model function"""
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        """calls the stored model function with rng and returns the result"""
        return self.model(rng)
            

def propagate(rng: np.random.Generator, inputs: list[RandomInput], function: Callable[..., Any], n_samples: int) -> np.ndarray:
    """propagate sampled input values through a function
    Args:
        rng (np.random.Generator): random number generator to draw samples.
        inputs (list[RandomInput]): list of RandomInput objects to sample from.
        function (Callable): function that receives one sampled value per input.
        n_samples (int): number of MC samples to run. Must be a positive number.

    Returns:
        np.ndarray: array containing the evaluated function output for each sample.

    Raises:
        ValueError: if n_samples is less than one.
    """

    if n_samples < 1:
        raise ValueError("n_samples must be a positive integer")

    results = []
    for n in range(n_samples):
        sampled_inputs = [inp.sample(rng) for inp in inputs] #gets one value from each input
        results.append(function(*sampled_inputs)) #calculates function output and saves it

    return np.array(results)