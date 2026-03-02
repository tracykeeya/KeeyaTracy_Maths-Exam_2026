# company observes that the number of customer arrivalsfollows a poisson distribution with an average of 5 customers per day. 
#generate 1000 random samples fro this poison distribution using python
#importnumpy for numerical operations
import numpy as np
# Import matplotlib for plotting graphs
import matplotlib.pyplot as plt
#Average number of customers per day (lambda)
lambda_value = 5  
samples = 1000  # Number of samples to generate

# Generating random samples from Poisson distribution
poisson_samples = np.random.poisson(lambda_value, samples)



#Calculate and printthe mean and variance of the generated samples
mean_samples = np.mean(poisson_samples)
variance_samples = np.var(poisson_samples)

print("Mean of samples:", mean_samples)
print("Variance of samples:", variance_samples)


#plotting the histogram of the samples to visualize the distribution
plt.hist(poisson_samples, bins=range(0, 20), edgecolor='black')
plt.title('Poisson Distribution (λ=5)')
plt.xlabel('Number of Customers')
plt.ylabel('Frequency')
plt.show()