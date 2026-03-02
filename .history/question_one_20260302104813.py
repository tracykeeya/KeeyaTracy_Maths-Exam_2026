import numpy as np

x = np.array([[25, 2],[5, 26],[3, 7]])
#qn1(a)

print(x.shape)

#qn1(a)

print(x.T)

#qn1(b)
x = np.array([[25, 2],[5, 26],[3, 7]])

print(x*3)


#qn1(c)generate a new matrix A =([[3, 4], [5, 6], [7, 8]]).Comutethe matrix multiplication of matrices X and A.(note the condition for mtrix multiplication must satisfy a certain rule )

#qn1(d)
x = np.array([[25, 2],[5, 26],[3, 7]])

A = np.array([[3, 4], [5, 6], [7, 8]])
print(A)

# Matrix multiplication of x and A
print(np.dot(x, A.T ))  # Transpose A to match the dimensions for multiplication