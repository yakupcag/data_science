import numpy as np

dizi1=np.array([1,2,3,4,99,45,67,12,61,65,23,53,17])

boolean_mask=(dizi1>50) & (dizi1<65)

secilmis_dizi=dizi1[boolean_mask]

print(secilmis_dizi)