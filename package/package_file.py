#The propagate function should take an rng, a list of inputs descriptions, a function to propagate values through, and a number of samples. 
# Inside the function, i wanna create a list to store the sampled values per input so all values go together in the function.
#It should loop through each input and check the input type. For constants, the value should remain the same, a normal distribution should draw random values using mean and std,
#a poisson distribution should draw numbers using its parameters, and an empirical distribution should draw samples randomly from a dataset.