
import pandas as pd 

  

# Cargar el dataset Titanic desde URL (formato CSV) 

url = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv' 

df_titanic = pd.read_csv(url) 

  

# Primeras filas 

print(df_titanic.head()) 

  

# Información general 

print(df_titanic.shape)   # (891, 12) 



