import numpy as np
import matplotlib as plt

#NCERT 4.6

#CHECK CONSISTENCY

arr1=np.array(([1,2],[2,3]))
if(np.linalg.det(arr1)==0):
    print("NO")
else:
    print("YES")

arr2=np.array(([5,-1,4],[2,3,5],[5,-2,6]))
if(np.linalg.det(arr2)==0):
    print("NO")
else:
    print("YES")


#SOLVING

arr3=np.array(([5,2],[7,3]))
arr4=np.array(([4,5]))
arr5=arr4.reshape((2,1))
x = np.linalg.solve(arr3,arr5)
print(x)

