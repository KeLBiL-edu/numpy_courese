import  numpy as np


#Transpose
A =np.array([[1,2,3],
             [4,5,6]])
A_transpose=A.T     #A_transpose =np.transpose(A)
print(A_transpose)

# Trace
B =np.array([[1,2,3],
             [4,5,6],
             [7,8,9]])
trace_B=np.trace(B)   # trace_B=np.sun(np.diag(B))
print(trace_B)

# Inverse
C =np.array([[4,7],
             [2,6]])
C_inv=np.linalg.inv(C)
print(C_inv)
I =np.dot(C,C_inv)
print(I)

# Determinant
D=np.array([[3,8],
            [4,6]])
det_D=np.linalg.det(D)  # 3x6 - 8x4=-14
print(det_D)


# Equations   1) 2x + y=5, 2) x - 3y=-4
A =np.array([[2,1],
             [1,-3]])
b=np.array([5,-4])
x=np.linalg.solve(A,b)   # x =np.dot(np.linalg.inv(A),b)
print(x)

#
# Eigenvalues
E =np.array([[4,-2],
             [1,1]])
eigenvalues, eigenvectors =np.linalg.eig(E)
print('-----------------------eigenvalues---------------------')
print(eigenvalues)
print(eigenvectors)
for i in range(len(eigenvalues)):
    v =eigenvectors[:,i]
    lam =eigenvalues[i]
    result =np.dot(E,v)
    expected=lam* v
    print(np.allclose(result, expected))  #True

