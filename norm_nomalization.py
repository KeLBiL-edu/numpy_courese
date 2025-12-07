import  numpy as np

# simple Norm
x =np.array([3,4])
norm_x=np.linalg.norm(x)
print(norm_x)

y=np.array([2,4,4])
norm_y=np.linalg.norm(y)
print(norm_y)

# Normalization
print('--------------x vector -------------------')
e=x/norm_x
print(e)
print('--------------y vector -------------------')
e1=y/norm_y
print(e1)

# check Normalization
norm_e=np.linalg.norm(e)
print(norm_e)

