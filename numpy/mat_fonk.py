import numpy as np

dizi1=np.array([1,2,3,4,5])
dizi2=np.array([6,7,8,9,10])

toplam=np.add(dizi1,dizi2) # dizileri toplama       [ 7  9  11  13  15 ]
fark=np.subtract(dizi2,dizi1)  # dizileri çıkarma   [ 5  5  5  5  5 ]
carpim=np.multiply(dizi2,dizi1)  # dizileri çarpma  [ 6 14 24 36 50]
bol=np.divide(dizi2,dizi1)  # dizileri bölme        [ 6.  3.5  2.66666667  2.25  2. ]

ust_al=np.power(dizi2,3)
karekok=np.sqrt(dizi1)
ortalama=np.mean(dizi2)
varyans=np.var(dizi2)
standart_sapma=np.std(dizi2)

print(standart_sapma)