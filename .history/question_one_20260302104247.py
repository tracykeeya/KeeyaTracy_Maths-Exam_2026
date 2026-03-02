import numpy as np

x = np.array([[25, 2],[5, 26],[3, 7]])
#qn1(a)

print(x.shape)

#qn1(a)

print(x.T)

#qn1(b)
x = np.array([[25, 2],[5, 26],[3, 7]])

print(x*3)


#qn1(c)generate a new matrix A =([[3, 4], [5, 6], [7, 8]])
A = np.array([[3, 4], [5, 6], [7, 8]])
print(A)

#qn1(d)add A and x
print(A+x)

#qn1(e)subtract A from x
print(x-A)

#qn1(f)divide x by A
print(x/A)

#qn1(g)find the dot product of x and A