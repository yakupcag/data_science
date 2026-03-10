import pandas as pd
# pip install openpyxl (excel için gerekli)

df = pd.read_excel('pandas/teknolojik_urunler.xlsx')

ortalama_fiyat=df["Fiyat (TL)"].mean()

kategorik_siralama=df.groupby("Kategori")["Satış"].sum()

# en çok gelir getiren ürünün bilgilerini bulma
max_gelir=df.loc[df["Toplam Fiyat (TL)"].idxmax()]

fiyat_ust_urunler=df[df["Fiyat (TL)"] > 3000]

fiyat_ust_urunler.to_excel('pandas/fiyat_ust_urunler.xlsx', index=False)

urun_kategori_satis=df.groupby("Kategori")["Toplam Fiyat (TL)"].sum()