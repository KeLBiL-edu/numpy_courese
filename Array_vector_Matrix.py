import numpy as np



# X =3   #0D  scalar
# V=np.array([1,2,3])  #1D  Vector
#
# m=np.array([[1,2],
#             [3,4]])    # 2D  Matrix
#
# arr_1d=np.array([1,2,3])   #1D
# arr_2d =np.array([[1,2],[3,4]])  #2D
# arr_3d=np.random.rand(2,2,3)    #3D
#
# type(np.array([2,3,4]))

# Vector

# x=np.array([1,2,3])   # vector (1D)
# y=np.array([1,3,4])  # matrix (1D)
#
# print(x + y)  # [2,5,7]
# print(x * y)  #  [1,6,12]
# print(x**2)   # [1,4,9]


# arr=np.array([[1,2,3],[4,5,6]])
# print(arr.shape)     # 2 row , 3 columns
# print(arr.size)    #total elements =6
# print(arr.dtype)    # data type (int)

# Create array
np.zeros((2,3))  # all zeros
np.ones((3,3))  # all ones
np.eye(3)   # identity matrix
np.random.rand(2,2)  # random numbers

arr =np.array([[10,20,30],
               [40,50,60],
               [70,80,90]])

print(arr.shape)
print(arr[0,1])   # 0 ,1 ,2 3,
print(arr[:,1])  # column 1
print(arr[1,:])  # row


arr1=np.array([1,2,3,4,5,6,7,8])
print(np.mean(arr1))
print(np.std(arr1))
print(np.max(arr1))



print('---------------Machine Learning --------------')
X =np.array([[1,2],[2,3],[3,4],[4,5]])
y=np.array([2,3,4,5])

theta =np.linalg.inv(X.T @ X) @ X.T @ y

print(theta)  # weights of model







