import numpy as np
from collections.abc import Callable
from typing import Any
from .kinds import RandomInput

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