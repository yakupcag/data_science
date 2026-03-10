import pandas as pd

serie=pd.Series([10,20,30,40],index=["a","b","c","d"])

data = {
    "Fiyat": [
        40, 50, 60, 35, 85, 120, 45, 95, 55, 110, 30, 75,
        42, 52, 65, 38, 88, 130, 48, 90, 58, 115, 32, 78,
        41, 49, 62, 36, 82, 125, 46, 92, 56, 112, 31, 76
    ],
    "Satış": [
        30, 20, 15, 45, 12, 8, 38, 10, 25, 7, 50, 18,
        28, 18, 14, 40, 10, 6, 35, 11, 22, 5, 48, 16,
        29, 21, 13, 42, 13, 7, 36, 9, 24, 6, 52, 17
    ],
    "Kategori": [
        "Roman", "Tarih", "Yazılım", "Şiir", "Akademik", "Tıp", 
        "Çocuk", "Ekonomi", "Psikoloji", "Mühendislik", "Dergi", "Biyografi",
        "Roman", "Tarih", "Yazılım", "Şiir", "Akademik", "Tıp", 
        "Çocuk", "Ekonomi", "Psikoloji", "Mühendislik", "Dergi", "Biyografi",
        "Roman", "Tarih", "Yazılım", "Şiir", "Akademik", "Tıp", 
        "Çocuk", "Ekonomi", "Psikoloji", "Mühendislik", "Dergi", "Biyografi"
    ]
}

df=pd.DataFrame(data)

df["Toplam Gelir"]=df["Fiyat"]*df["Satış"]

print(df.head()) # İlk beş veri
print(df.info()) # veri seti ile ilgili bilgiler
print(df.describe()) # veri ile ilgili sayısal bilgiler
print(df["Satış"]) # istenilen verinin bilgilerini görme
print(df[["Kategori","Fiyat","Satış"]])

print(df.head())