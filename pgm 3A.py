import numpy as np

# Create matrix A
A = np.array([[0, 1, 2],
              [3, 4, 5],
              [6, 7, 8]])

print("\nMatrix A is:\n", A)

# Square of each element
print("\nSquare of matrix A is:\n", A**2)

# Cube of each element
print("\nCube of matrix A is:\n", A**3)

# Square root of each element
sqrt_A = np.sqrt(A)
print("\nSquare root of each element of A is:\n", sqrt_A)

# Add 0.5 to each element in Row 0
print("\nRow 0 after adding 0.5:\n", A[0] + 0.5)

# Create matrix B (same as A)
B = np.array([[0, 1, 2],
              [3, 4, 5],
              [6, 7, 8]])

print("\nMatrix B is:\n", B)

# Sum of A and B
C = A + B
print("\nSum of A & B is:\n", C)

# Using np.add()
print("\nSum of A & B using np.add():\n", np.add(A, B))

# Element-wise multiplication
Sca_M = A * B
print("\nProduct of A & B is:\n", Sca_M)

# Average, Mean, Std, Variance
print("\nAverage of elements of A:", np.average(A))
print("Mean of elements of A:", np.mean(A))
print("Standard Deviation of elements of A:", np.std(A))
print("Variance of elements of A:", np.var(A))

# Maximum and Minimum
print("\nMaximum element of A:", np.max(A))
print("Minimum element of A:", np.min(A))
print("Maximum in each row of A:", np.max(A, axis=1))
print("Minimum in each column of A:", np.min(A, axis=0))

# Shape, Size, Type
print("\nShape of A:", A.shape)
print("Number of elements in A:", A.size)
print("Class type of A:", type(A))

# Various Slicing Examples
print("\n Returns \n", A[0, 1])
print("\n Returns \n", A[0:2])
print("\n Returns \n", A[:, 2])
print("\n Returns \n",A[1:3,1:2])