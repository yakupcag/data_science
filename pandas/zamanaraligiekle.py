import numpy as np
import pandas as pd

df=pd.read_excel("pandas/teknolojik_urunler.xlsx")

df["Tarih"]=pd.to_datetime(np.random.choice(pd.date_range("2022-01-01","2022-03-03"), size=len(df)))

df.to_excel("pandas/teknolojik_urunler_zamanlı_veri.xlsx",index=False)

print(df.head())