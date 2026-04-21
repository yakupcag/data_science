import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score

maas_verisi = {
    "Deneyim_Yil": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Maas_TL": [25000, 31000, 38000, 44000, 52000, 60000, 67000, 75000, 82000, 90000]
}

df=pd.DataFrame(maas_verisi)

X=df[["Deneyim_Yil"]]
y=df["Maas_TL"]

X_train, X_test, y_train, y_test=train_test_split(X,y , test_size=0.2, random_state=42)
model=DecisionTreeRegressor()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)

accuracy=r2_score(y_test,y_pred)

print(f"Model doğruluk oranı : {accuracy}")

deneyim=int(input("Deneyim Yıl girin : "))

kullanici_veri=pd.DataFrame([[deneyim]],columns=["Deneyim_Yil",])
tahmin=model.predict(kullanici_veri)

print(f"{deneyim} yıl için maaş beklentisi : {tahmin.item():.2f} TL")