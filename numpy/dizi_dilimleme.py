import numpy as np

arr=np.array([12,34,21,6,45,9,81])

eleman=arr[2]
arr[2]=0

print(eleman)
print(arr[2])