import numpy as np
from .kinds import RandomInput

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

