import numpy as np

data=np.loadtxt("data.txt",delimiter=" ") # delimiter ( split gibi böl )

satir_toplam=np.sum(data,axis=1)

print(satir_toplam)

np.savetxt("satir_toplam.txt",satir_toplam,fmt="%d") # Sadece manipüle etiğimiz veri dişarı aktarılır

output_data=np.column_stack((data,satir_toplam))
np.savetxt("veri_ve_satir_toplam.txt",output_data,fmt="%d",delimiter=" ")