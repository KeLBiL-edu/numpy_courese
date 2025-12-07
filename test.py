# import numpy as np
# from PIL import Image
# from sklearn.decomposition import PCA
# import warnings
#
#
# def compress_image(image_path, n_components=50):
#     # رەسىمنى يۈكلەش
#     img = Image.open(image_path)
#     img_array = np.array(img)
#
#     # ئەسلى رەسىم شەكلىنى ساقلاپ قويۇش
#     original_shape = img_array.shape
#
#     # رەسىمنى 2D شەكلىگە ئايلاندۇرۇش (پىكسېللار × رەڭلەر)
#     flattened = img_array.reshape(-1, 3)
#
#     # ئەڭ كۆپ ئاساسىي ئۆلچەم سانىنى بېكىتىش
#     max_components = min(flattened.shape[0], flattened.shape[1])
#     if n_components > max_components:
#         n_components = max_components
#         warnings.warn(
#             f"n_components {n_components} غا تۆۋەنلىتىلدى، چۈنكى ئەڭ كۆپ ئاساسىي ئۆلچەم سانى {max_components}")
#
#     # PCA نى قوللىنىش
#     pca = PCA(n_components=n_components)
#     compressed = pca.fit_transform(flattened)
#     reconstructed = pca.inverse_transform(compressed)
#
#     # ئەسلى شەكلىگە قايتۇرۇش
#     compressed_img = reconstructed.reshape(original_shape)
#     compressed_img = np.clip(compressed_img, 0, 255).astype(np.uint8)
#
#     # سىغدىراش نىسبىتىنى ھېسابلاش
#     original_size = img_array.size
#     # سىغدىلغان سانلار: ئاساسىي ئۆلچەملەر + سىغدىلغان ماترىتسا
#     compressed_size = (n_components * 3 * img_array.shape[0] * img_array.shape[1] +
#                        n_components * 3)
#     compression_ratio = compressed_size / original_size
#
#     return compressed_img, compression_ratio
#
#
# # مىسال
# compressed, ratio = compress_image("AI_Uyghur.png", n_components=50)
# print(f"سىغدىراش نىسبىتى: {ratio:.2%}")
#
# # سىغدىلغان رەسىمنى ساقلاش
# compressed_img = Image.fromarray(compressed)
# compressed_img.save("compressed_AI_Uyghur.png")

#
# # 1. لازىملىق كىتابخانىلار
# import numpy as np
# from sklearn.decomposition import PCA
#
# # 2. مىسال سانلىق مەلۇمات (4 نوپۇس، 3 ئۆلچەم)
# X = np.array([
#     [2.0, 0.0, 0.0],
#     [0.0, 1.0, 0.0],
#     [0.0, 0.0, 1.0],
#     [2.0, 1.0, 1.0]
# ])
#
# # 3. PCA نى تەڭشەش: 2 ئۆلچەمگە چۈشۈرۈش
# pca = PCA(n_components=2)
#
# # 4. ئۆگىنىش ۋە ئايلاندۇرۇش (fit_transform بىرلىكتە)
# Z = pca.fit_transform(X)
#
# # 5. ئۇنتۇلماس ئۇچۇر: كۆرسىتىدىغان مەلۇماتلار
# print("قىسمان ئىزاھات (explained variance ratio):", pca.explained_variance_ratio_)
# print("چۈشكەن نەتىجە:\n", Z)


