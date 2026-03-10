import numpy as np

# Tek boyutta birlestirme
arr=np.array([12,34,21,6,45,9,81])
array=np.array([2,5,34,76,67,8,521,90,43])

birlesik_1_dizi=np.concatenate((arr,array))

# 2 boyutta birlestirme
arr1=np.array([[12,34,21],[6,45,9]])
arr2=np.array([[13,31,87],[5,77,21]])

birlesik_2_dizi=np.concatenate((arr1,arr2)) # Alt alta ekler

birlesik_3_dizi=np.hstack((arr1,arr2)) # Yan yana ekler             Horizontol
birlesik_4_dizi=np.vstack((arr1,arr2)) # Alt alta ekler             Vertical
print(birlesik_4_dizi) 
