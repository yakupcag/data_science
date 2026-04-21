import pandas as pd
import numpy as np

data = {
    'Musteri_ID': [101, 102, 103, 104, 105, 106],
    'Harcama': [2500, np.nan, 3200, 15000, 4100, np.nan], 
    'Sehir': ['İstanbul', 'Ankara', 'istanbul', 'İzmir', 'ANKARA', 'Bursa'], 
    'Memnuniyet_Skoru': [4, 5, 3, 2, 4, np.nan]
}

df=pd.DataFrame(data)

df["Sehir"]=df["Sehir"].str.capitalize()
df["Harcama"]=df["Harcama"].fillna(df["Harcama"].mean())
df=df.dropna(subset=['Memnuniyet_Skoru'])

uc_deger_musteriler=df[df["Harcama"] <= 10000]
sehir_harcamalar=df.groupby("Sehir")["Harcama"].sum()

print("--- Temizlenmiş Veri Seti ---")
print(df)
print("\n--- Şehir Bazlı Toplam Harcamalar ---")
print(sehir_harcamalar)