#The propagate function should take an rng, a list of inputs descriptions, a function to propagate values through, and a number of samples. 
# Inside the function, i wanna create a list to store the sampled values per input so all values go together in the function.
#It should loop through each input and check the input type. For constants, the value should remain the same, a normal distribution should draw random values using mean and std,
#a poisson distribution should draw numbers using its parameters, and an empirical distribution should draw samples randomly from a dataset.


from collections.abc import Callable

from typing import Any
import numpy as np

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

    if n_samples < 0:
        raise ValueError("n_samples must not be negative")

    sampled_inputs = []
    for item in inputs:
        type_ = item[0] #checks what input type it is

        if type_ == "constant":
            samples = np.full(n_samples, item[1])
        elif type_ == "normal":
            samples = rng.normal(loc=item[1], scale=item[2], size=n_samples) #loc: mean, scale: std
        elif type_ == "poisson":
            samples = rng.poisson(lam=item[1], size=n_samples) #lam: expected rate
        elif type_ == "empirical":
            samples = rng.choice(item[1], size=n_samples) #item[1]: the data set that is drawn from
        elif type_ == "uniform":
            samples = rng.uniform(low=item[1], high=item[2], size=n_samples)
        else:
            raise ValueError(f"unknown input type: {type_}") #raises ValueError if the input type is not any of the above

        sampled_inputs.append(samples)
    return function(*sampled_inputs)

#Uniform, poisson