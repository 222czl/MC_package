#The propagate function should take an rng, a list of inputs descriptions, a function to propagate values through, and a number of samples. 
# Inside the function, i wanna create a list to store the sampled values per input so all values go together in the function.
#It should loop through each input and check the input type. For constants, the value should remain the same, a normal distribution should draw random values using mean and std,
#a poisson distribution should draw numbers using its parameters, and an empirical distribution should draw samples randomly from a dataset.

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
            

def propagate(rng: np.random.Generator, inputs: list[tuple], function: Callable, n_samples: int) -> np.ndarray:
    """propagate sampled input values through a function
    Args:
        rng (np.random.Generator): random number generator to draw samples
        inputs (list[tuple]): list of input tuples specifies distribution type and parameters: ("constant", value), ("normal", mean, std), ("poisson", rate), ("empirical", data) or ("uniform", low, high)
        function (Callable): function that receives the sampled value for each input
        n_samples (int): number of samples drawn per input. Must be a positive number.
    Returns:
        np.ndarray: result of evaluating "function" on the sampled input arrays
    Raises:
        ValueError: if n_samples is negative, if the input has an unknown type
    """
#Uniform, poisson