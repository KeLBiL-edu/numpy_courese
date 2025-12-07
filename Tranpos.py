import  numpy as np
w=np.array([1,2,3])

x =np.array([0.5,1,1.5])
#print(np.dot(w,x))

coef=np.array([[3,1],[1,3]])
dep=np.array([9,0])
ans =np.linalg.solve(coef,dep)

print(ans)

print(3*ans[0] + ans[1])
print(1*ans[0] + 3*ans[1])

import numpy as np

# 1) Sample Data (4 Features)
X = np.array([[2, 4, 1, 3],
              [5, 8, 2, 4],
              [6, 9, 3, 6]])

# 2) Mean Subtract
X_centered = X - np.mean(X, axis=0)

# 3) Covariance Matrix
cov = np.cov(X_centered.T)

# 4) Eigenvalues / vectors
values, vectors = np.linalg.eig(cov)

# 5) Select biggest eigenvector → Project
X_reduced = X_centered.dot(vectors[:, :2])

print("Original Shape:", X.shape)
print("Reduced Shape:", X_reduced.shape)
print("Reduced Data:\n", X_reduced)


