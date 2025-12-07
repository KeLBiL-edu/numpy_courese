# from sklearn.datasets import load_iris
# from sklearn.decomposition import PCA
# import numpy as np
#
# # 1. مەلۇماتنى ئالىش
# X, y = load_iris(return_X_y=True)
#
# # 2. PCA ئىشلىتىش
# pca = PCA(n_components=2)
# X_pca = pca.fit_transform(X)
#
# print("ئۇچۇر ساقلاندى:", pca.explained_variance_ratio_.sum())
# # نەتىجە: ~0.978 → 97.8% ئۇچۇر ساقلاندى!

# from sklearn.datasets import load_iris
# from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
#
# X, y = load_iris(return_X_y=True)
#
# # LDA: ماكسيمۇم 2 ئۆلچەم (c-1 = 3-1=2)
# lda = LinearDiscriminantAnalysis(n_components=2)
# X_lda = lda.fit_transform(X, y)
#
# print("LDA نىڭ كىچىكلىتىلگەن ئۆلچىمى:", X_lda.shape[1])
# # LDA نىڭ ماكسيمۇم ئۆلچىمى: سىنپ سانى - 1

from sklearn.datasets import fetch_openml
from sklearn.manifold import TSNE
import matplotlib.pyplot as plt

# 1. MNIST نىڭ بىر قىسىمى
X, y = fetch_openml('mnist_784', version=1, return_X_y=True, as_frame=False)
X, y = X[:1000], y[:1000]  # تېزلىك ئۈچۈن

# 2. t-SNE
tsne = TSNE(n_components=2, random_state=42)
X_tsne = tsne.fit_transform(X)

# 3. چىزىش (كوددا يوق، نەتىجە سۈنئىي)
print("t-SNE نەتىجىسى:", X_tsne.shape)
# نەتىجە: (1000, 2) — ھەر بىر رەسىم 2D نۇقتا