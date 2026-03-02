import numpy as np

x = np.array([[25, 2],[5, 26],[3, 7]])
#qn1(a)

print(x.shape)

#qn1(a)
x_transpose = x.T
print(x_transpose)

#qn1(b)
x = np.array([[25, 2],[5, 26],[3, 7]])

print(x*3)


#qn1(c)
x = np.array([[25, 2],[5, 26],[3, 7]])

A = np.array([[3, 4], [5, 6], [7, 8]])
print(A)


#Transposing A
A_transpose = A.T
matrix = np.dot(x, A_transpose)
print(matrix)

#qn1(c)compute the multiplication of matrices (A and x)
matrix = np.dot(x, A)
print(matrix)
# #qn1(d)compute the inverse of the result of multipication of matrices (A and x)
# result_inverse = np.linalg.inv(matrix)
# print(result_inverse)


# # Compute the inverse of the result of multiplication of matrices (A and x)
# result_inverse = np.linalg.inv(matrix)
# print(result_inverse)