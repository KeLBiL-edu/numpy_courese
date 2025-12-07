import numpy as np

# scalar   2,2,999999, 3333, 2.6 0D

# vector     distence ,  direction , start , end   1D

vec =np.array([1,2,3])     # 0,1
#print(vec)

# Matrix   row , column  2D
matrix_2x3 =np.array([[1,2,3],
                      [4,5,6]])
#print(matrix_2x3)

# Array  1D,2D,3D

vector_1d=np.array([1,2,3,4,5])    # 1D array
matrix_2d=np.array([[1,2],[3,4]])  # 2D array
cube_3d =np.array([[[1,2],[3,4]],
                   [[5,6],[7,8]]])  #3D array


# tensor examples
scalar_tensor=np.array(9)    #0D (scalar) tensor

vector_tensor=np.array([2,3,4,5])   #1D (vector ) tensor

matrix_tensor=np.array([[1,2],[3,4]]) #2D  (matrix) tensor

tensor_3d =np.array([[[1,2,3],
                      [4,5,6]],
                     [[7,8,9],
                      [10,11,12]]])   #3d Tensor
batch_of_images =np.random.rand(3,264,54,3)   #RGB  red, green, black

# Opprations
#vector
a =np.array([1,2,3])
b=np.array([4,5,6])
#print(a * b)   # - , + ,* ,/

# matrix
a1 =np.array([[1,2,3],[4,5,6]])
b1=np.array([[7,8,9], [10,11,12]])

#print(a1 + b1)
print(a1.shape)
print(a1.size)
print(a1.dtype)
np.zeros((2,3))  # all zeros
np.ones((3,3))
np.eye(3)
np.random.rand(2,2)








