import numpy as np

# Çok boyuta yükseltme
original_array=np.array([2,5,9,34,76,3,6,67,8,521,90,43])

new_arr=original_array.reshape(3,4)

print(new_arr)
print(new_arr.base)


# Tek boyuta indirgeme
arr=np.array([
    [2,5,9,34],
    [76,3,6,67],
    [8,521,90,43]
    ])

newcopy_arr=arr.flatten() #copy()
print("*"*30)
print(newcopy_arr)
print(newcopy_arr.base)

newview_arr=arr.ravel() #view()
print("*"*30)
print(newview_arr)
print(newview_arr.base)


# Dizi ters çevirme
print("*"*30)
print(np.flip(arr,axis=0)) # axis 0 olursa satırlar 1 olursa sütünlar yer değiştirir

print(np.flipud(arr)) # satırların yerini değiştirir
print(np.fliplr(arr)) # sütunların yerini değiştirir
