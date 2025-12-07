import numpy as np
from  sklearn.decomposition import  PCA
from sklearn.preprocessing import StandardScaler

# example: 100 samples, 5 features
np.random.seed(42)
X=np.random.rand(100,5)


#step 1 standardize
scaler =StandardScaler()
X_std=scaler.fit_transform(X)

#step 2  apply PCA to reduce to 3D
pca=PCA(n_components=3)
X_3d=pca.fit_transform(X_std)

#step 3 check explained variance   (100,3)
print('Explained variance ratio per component:', pca.explained_variance_ratio_)
print('Total Variance preserved:', np.sum(pca.explained_variance_ratio_))

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(X_3d[:, 0], X_3d[:, 1], X_3d[:, 2], alpha=0.7)
ax.set_xlabel('PC1')
ax.set_ylabel('PC2')
ax.set_zlabel('PC3')
plt.title('5D Data Reduced to 3D with PCA')
plt.show()