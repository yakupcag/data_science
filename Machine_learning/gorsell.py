import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_excel("Machine_learning/karar_agaci_veri_100.xlsx")

# yaş ile hastalık arasındaki ilişkiyi görselleştirme

plt.figure(figsize=(10,6))  # figsize = (genişlik,yükseklik)
sns.histplot(data=df, x="Yas", hue="Hastalik", multiple="dodge", kde=True)
plt.title("Yaş Dağılmı ve Hastalık Durumu")
plt.xlabel("Yaş")
plt.ylabel("Kişi Sayısı")
plt.show()

plt.figure(figsize=(10,6))  # figsize = (genişlik,yükseklik)
sns.histplot(data=df, x="Kan_Basinci", hue="Hastalik", multiple="dodge", kde=False)
plt.title("Kan Basınncı ve Hastalık Durumu")
plt.xlabel("Kan Basıncı")
plt.ylabel("Kişi Sayısı")
plt.show()

plt.figure(figsize=(10,6))  # figsize = (genişlik,yükseklik)
sns.histplot(data=df, x="Kolesterol", hue="Hastalik", multiple="dodge", kde=False)
plt.title("Kolesterol ve Hastalık Durumu")
plt.xlabel("Kolesterol")
plt.ylabel("Kişi Sayısı")
plt.show()