import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split #model eğitimi
from sklearn.linear_model import LinearRegression #ilişki
from sklearn.metrics import mean_squared_error #hatalar


ev_veri_seti = {
    "metrekare": [120,250,175,300,220],
    "oda_sayisi":[3,5,4,6,4],
    "fiyat_tl": [2400000,5000000,3500000,6000000,4400000]
}

df=pd.DataFrame(ev_veri_seti)

X=df[["metrekare","oda_sayisi"]]
y=df[["fiyat_tl"]]

X_train,X_test,y_train,y_test=train_test_split(X,y , test_size=0.2,random_state=42)

model=LinearRegression()
model.fit(X_train,y_train) #modeli eğit

#Veriyi test et doğruluğu bul
#y_predict=model.predict(X_test) # test verisiyle tahmin
#mse=mean_squared_error(y_test,y_predict) # ortalama kare hatası
#rmse=np.sqrt(mse)
# print(f"Ortalama Hata (MSE) : {rmse}")

ev_buyuklugu=float(input("Lütfen dairenin alanını m2 cinsinden girin : "))
oda_sayi=int(input("Oda sayısını girin : "))

tahmini_fiyat=model.predict([[ev_buyuklugu,oda_sayi]])
print(f"Evin tahmini fiyatı : {tahmini_fiyat.item():.2f} TL") #2f virgülden sonra 2 hane al