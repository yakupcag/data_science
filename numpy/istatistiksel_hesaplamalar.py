import numpy as np

dizi1=np.array([1,2,3,4,99])

max_sayi=np.max(dizi1)
min_sayi=np.min(dizi1)

toplam=np.sum(dizi1)
kume_toplam=np.cumsum(dizi1)

print(kume_toplam)