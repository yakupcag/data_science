import numpy as np

kitapa_fiyatlari=np.array([25,30,15,40,50,45])
Satis_adetleri=np.array([100,150,30,75,40,10])
kategoriler=np.array(["Roman","Yazilim","Cocuk","Din","Tarih","Bilim"])

toplam_gelir=kitapa_fiyatlari*Satis_adetleri

print(kategoriler)
print(toplam_gelir)

ortalama_fiyat=np.mean(kitapa_fiyatlari)
max_fiyat=np.max(kitapa_fiyatlari)
min_fiyat=np.min(kitapa_fiyatlari)

print(f"Ortalama Fiyat: {int(ortalama_fiyat)}")
print(f"Max Fiyat: {max_fiyat}")
print(f"Min Fiyat: {min_fiyat}")

romanlar=kitapa_fiyatlari[kategoriler=="Roman"]
satislar=Satis_adetleri[kategoriler=="Roman"]

print(f"Roman Fiyatları: {romanlar}")
print(f"Satış Adetleri: {satislar}")
print(f"Roman Cirosu: {satislar*romanlar}")

veri=np.array([kitapa_fiyatlari,Satis_adetleri])
veri_resharped=np.reshape(veri,(2,-1))
print(f"Birleştirilmiş verimiz:\n{veri_resharped}")