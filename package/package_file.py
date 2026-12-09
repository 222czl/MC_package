#The propagate function should take an rng, a list of inputs descriptions, a function to propagate values through, and a number of samples. 
# Inside the function, i wanna create a list to store the sampled values per input so all values go together in the function.
#It should loop through each input and check the input type. For constants, the value should remain the same, a normal distribution should draw random values using mean and std,
#a poisson distribution should draw numbers using its parameters, and an empirical distribution should draw samples randomly from a dataset.

import numpy as np
from collections.abc import Callable

def propagate(rng: np.random.Generator, inputs: list[tuple], function: Callable, n_samples: int) -> np.ndarray:
    """propagate sampled input values through a function
    Args:
        rng (np.random.Generator): random number generator to draw samples
        inputs (list[tuple]): list of input tuples specifies distribution type and parameters: ("constant", value), ("normal", mean, std), ("poisson", rate) or ("emperical", data)
        function (Callable): function that recieves the sampled value for each input
        n_samples (int): number of samples drawn per input
    Returns:
        np.ndarray: result of evaluating "function" on the sampled input arrays
    """