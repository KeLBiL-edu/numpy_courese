import numpy as np

# scalar , vector , matrix , operations , norm, normalization, orthonormalization
# Transpose , Trace , inverse matrix, determinant
# a =np.array([1,2,3])
# print(a.T)
# print('-----------------Matrix=------------------')
# b=np.array([[1],
#             [2],
#             [3]
#             ])
# print(b)
# print(b.T)
#
# print('--------------2x2--------------------')
#
# c=np.array([[1,2],[3,4]])
# print(c)
# print(c.T)

# Trace
at=np.array([[1,2],[3,4]])
# print(at)
# print(at.trace())

#Inverse Matrix
ai=np.array([[1,2],[3,4]])
print('-----------------------Inverse -----------------')
print(ai)
a_inve=np.linalg.inv(ai)

print(a_inve)