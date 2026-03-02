# company observes that the number of customer arrivalsfollows a poisson distribution with an average of 5 customers per day. 
#generate 1000 random samples fro this poison distribution using python

import numpy as np

# Parameters# Average number of customers per day (lambda)
lambda_value = 5  # Average number of customers per day
samples = 1000  # Number of samples to generate

# Generate random samples from Poisson distribution
poisson_samples = np.random.poisson(lambda_value, samples)

# Print the first 10 samples
print("First 10 samples:", poisson_samples[:10])