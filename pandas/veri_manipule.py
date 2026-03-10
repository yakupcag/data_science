import pandas as pd

df=pd.read_excel('pandas/teknolojik_urunler1.xlsx')

# Eksik verileri kontrol etme
eksik_veriler=df.isnull()

# Eksik verileri temizleme ( Satır bazında )
temizlenmis_df=df.dropna()

# Eksik verileri doldurma
doldurulmus_df=df.fillna("Değer Yok")

# verilerin türünü değiştirme
df["Fiyat (TL)"]=df["Fiyat (TL)"].astype(float)

# Eksik verileri doldurma ( Ortalama ile )
df["Fiyat (TL)"]=df["Fiyat (TL)"].fillna(df["Fiyat (TL)"].mean())

# Araya sütün ekleme
df.insert(2,"Yeni Sütun",range(1,len(df)+1))

df.to_csv("pandas/Yenilenmis_veri.csv",index=False)

# Verileri küçükten büyüğe sıralama
siralanmis_veri=df.sort_values(by="Fiyat (TL)",ascending=True)

# Fiyata göre kategori filtreleme
df_fiyat_ust=df[(df["Fiyat (TL)"] > 1500) & (df["Kategori"]=="Aksesuarlar") ]

# Seçili alanları getir
df_secili=df.loc[:,["Ürün Adı","Fiyat (TL)"]]

# Seçilen kadar satırdaki veriyi getir
df_ilk_veriler=df.iloc[:12,:]

# Sql tarzı sorgu
df_sorgu=df.query("Satış > 3")

# Çekilen veriden istenilen verileri alma
df_kategori=df[df["Kategori"].isin(["Bilgisayarlar","Mobil Cihazlar"])]

print(df_kategori)