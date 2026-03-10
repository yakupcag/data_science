import numpy as np
import pandas as pd

try:
    df=pd.read_csv("Kendi_Kodlarım/Aylik_veriler.csv",index_col=0)
    print("Dosya Başarıyla Okundu.")

except:
    print("Dosya Bulunamadı. Yeni dosya oluşturuluyor.")
    sales_data=np.random.randint(100,500,12)
    months=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    df=pd.DataFrame(sales_data, index=months, columns=['Satış Miktarı'])
    df.to_csv("Kendi_Kodlarım/Aylik_veriler.csv",index=False)
    print("Yeni Dosya Oluşturuldu.")

df["Birim Fiyat"]=250
df["Toplam Ciro"]=df["Birim Fiyat"]*df["Satış Miktarı"]
ortalama_satis=df["Satış Miktarı"].mean()
df["Performans"]=np.where(df["Satış Miktarı"] > ortalama_satis,"Yüksek","Düşük")

yuksek_performansli_aylar=df[df["Performans"]=="Yüksek"]
yillik_ciro=np.sum(df["Toplam Ciro"])

print("\n--- Tüm Veri Tablosu ---")
print(df)
print(f"\nYıllık Toplam Ciro: {yillik_ciro} TL")
print("\nYüksek Performanslı Aylar:")
print(yuksek_performansli_aylar)

df.to_csv("Kendi_Kodlarım/Aylik_veriler.csv",index=True)