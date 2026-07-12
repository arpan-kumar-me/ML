import numpy as np

arr0=np.array([1,2,3,4])
arr1=np.arange(0,5,1.5)
arr2=np.linspace(0,10,2,dtype=int)
arr4=np.ones(5)
arr5=np.zeros(5, dtype=int)
arr6=np.array([5,6,7,8])
arr7=np.empty(5)

arr8=np.array(["I am Arpan"])

print(arr0)
print(arr1)
print(arr2)
print(arr4[0])
print(arr5[:3])
print(arr6[1:])
print(arr7[1:2:2])
print(arr8)
print(arr0+arr6)
print(arr0-arr6)

