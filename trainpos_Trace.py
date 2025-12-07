import  numpy as np

from pythonprojects.day06 import label

#Norm, Normalization , orthonomalization
#Q   orthonorlmalization , R  Upper TrianGular

# basic (1,1,0), (0,-1,0)
a =np.array([[1,1],
             [1,-1],
             [0,0]])
q,r =np.linalg.qr(a)
print('Q orthonormalization: ')
print(q)
print('R Upper Triangular:')
print(r)

v1=np.array([1,1,0])
v2=np.array([0,1,1])
print(np.dot(v1,v2))

e1=v1/np.linalg.norm(v1)
print(e1)
proj=np.dot(v1,v1)*e1
u2 =v2-proj
print(u2)


A =np.array([[1,0],
             [1,1],
             [0,1]])

Q,R =np.linalg.qr(A)
print('------------------Q---------------')

print(Q)
print('-------------0-------------------')
print(np.dot(Q[:,0],Q[:,1]))

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

fig =plt.figure()
ax=fig.add_subplot(111, projecttion='3d')
ax.quiver(0,0,0,1,1,0, label='v1')
ax.quiver(0,0,0,0,1,1, label='v2')

ax.quiver(0,0,0, Q[0,0],Q[1,0],Q[2,0],label='e1 (orthonormalization)')
ax.quiver(0,0,0, Q[0,1],Q[1,1],Q[2,1],label='e2 (orthonormalization)')

ax.legend()
plt.show()



