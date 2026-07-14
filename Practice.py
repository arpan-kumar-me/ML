import numpy as np

a1=np.array([1,2,3])
a2=np.array([1,3,3])
a3=np.array([1,4,4])

atotal=np.vstack(a1,a2,a3)

a4=np.array([5,7,9])

print(np.linalg.det(atotal))

print(np.linalg.solve(atotal,a4))