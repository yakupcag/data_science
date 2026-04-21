import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

df=pd.read_excel("Machine_learning/karar_agaci_veri_100.xlsx")

X=df[["Yas","Kan_Basinci","Kolesterol"]]
y=df["Hastalik"]

X_train, X_test, y_train, y_test=train_test_split(X,y , test_size=0.2,random_state=42)
classifier=DecisionTreeClassifier()
classifier.fit(X_train,y_train)
y_pred=classifier.predict(X_test)

cm=confusion_matrix(y_test,y_pred)
disp=ConfusionMatrixDisplay(confusion_matrix=cm)

disp.plot()
plt.title("Matrix - Karar Ağacı")
plt.show()