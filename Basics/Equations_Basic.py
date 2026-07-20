import numpy as np
import matplotlib.pyplot as plt



a1=np.array([1,2,3])
a2=np.array([4,5,6])
a3=np.array([7,0,9])
a4=np.array([2,4,6])
a5=a4.reshape((3,1))

amain=np.vstack((a1,a2,a3))
acur=np.hstack((amain,a5))
x = np.linalg.solve(amain, a5)
