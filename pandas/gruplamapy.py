import pandas as pd

df=pd.read_excel("pandas/teknolojik_urunler.xlsx")

satislar=df.groupby("Kategori")["Satış"].sum()
satislar_fiyatr=df.groupby("Kategori")["Fiyat (TL)"].sum()
ort_satislar_fiyatr=df.groupby("Kategori")["Fiyat (TL)"].mean()

toplam_ve_ortalama=df.groupby("Kategori").agg(
    {
        "Satış":"sum",
        "Fiyat (TL)":"mean"
    }
)
enpahali_urun_numara=df.groupby("Kategori")["Fiyat (TL)"].idxmax()
en_pahali_urun_tablo=df.loc[df.groupby("Kategori")["Fiyat (TL)"].idxmax()]

satis_ust_gruplar=df.groupby("Kategori").filter(lambda x:x["Satış"].sum() > 10)

print(satis_ust_gruplar[["Kategori","Ürün Adı","Satış"]])