import numpy as np

arr = np.arange(24).reshape(2, 3, 4)

# print(arr)
# print(arr.shape)
# print(arr.ndim)
#print(type(arr))
# print(arr.dtype)
#print(arr)
arr2 = arr.reshape(4,2,3)
print(arr2)
#print(arr[1:2,:,0:2])
print("\n",arr2[1:3,:,1:],"\n")
print("\n",arr2[1:2,1:,1:],"\n")
arr3 = arr2[1:2,1:,1:]
arr4 = arr2[2:3,0:1,1:]
print("\n",arr2[2:3,0:1,1:],"\n")
arr5 = np.concatenate((arr3,arr4))
print("\n",arr5,"\n")


print(type(arr5))
