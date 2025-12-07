import numpy as np
#
# # create Diagonal (eye)   I
# E=np.eye(4)
# print(E)
# print('---------------------------TRI------------------')
# # create Triangular  Tri   RNN LSTM--tri
# TR=np.tri(4)
# print(TR)
#
# print('-------------ZERO------------')
# # create ZERO Matrix
#
# ZERO =np.zeros((2,3))
# print(ZERO)
#
# print('-----------------ones ---------------')
# ONES =np.ones((3,2))
# print(ONES)
#
#

# degree -> radian
theta =np.radians(45)   # 45 Giradus
#2D rotation matrix
R =np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta), np.cos(theta)]

])

print('Rotation Matrix:')
print(R)

# vector(x,y)
v=np.array([2,1])
v_rotated=R @ v   #or np.dot(R,v)
print('Original Vector:',v)
print('Rotated Vector:', v_rotated)





