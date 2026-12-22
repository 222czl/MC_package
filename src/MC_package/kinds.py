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
    

class Model(RandomInput):
    """input using a function that takes an rng and returns a value"""

    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        """stores the model function"""
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        """calls the stored model function with rng and returns the result"""
        return self.model(rng)
            