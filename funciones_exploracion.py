
import pandas as pd 

url = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv' 

df = pd.read_csv(url) 

  

# ── Ver primeras/últimas filas ─────────────────── 

df.head()        # Primeras 5 filas (default) 

df.head(10)      # Primeras 10 filas 

df.tail()        # Últimas 5 filas 

df.tail(3)       # Últimas 3 filas 

  

# ── Dimensiones ───────────────────────────────── 

df.shape         # (891, 12) → (filas, columnas) 

len(df)          # 891 → número de filas 

  

# ── Nombres de columnas ────────────────────────── 

df.columns       # Index(['PassengerId', 'Survived', ...]) 

list(df.columns) # Lista de nombres 

  

# ── Tipos de datos ─────────────────────────────── 

df.dtypes        # Tipo de cada columna (int64, float64, object) 

  

# ── Ver un registro específico ─────────────────── 

df.iloc[0]       # Primera fila por posición 

df.loc[0]        # Primera fila por etiqueta de índice 


df.info() 

  

# Output típico: 

# <class 'pandas.core.frame.DataFrame'> 

# RangeIndex: 891 entries, 0 to 890 

# Data columns (total 12 columns): 

#  #   Column       Non-Null Count  Dtype 

# ---  ------       --------------  ----- 

#  0   PassengerId  891 non-null    int64 

#  1   Survived     891 non-null    int64 

#  2   Pclass       891 non-null    int64 

#  3   Name         891 non-null    object 

#  4   Sex          891 non-null    object 

#  5   Age          714 non-null    float64  ← 177 valores nulos! 

#  6   SibSp        891 non-null    int64 

#  7   Parch        891 non-null    int64 

#  8   Ticket       891 non-null    object 

#  9   Fare         891 non-null    float64 

# 10   Cabin        204 non-null    object   ← 687 valores nulos! 

# 11   Embarked     889 non-null    object   ← 2 valores nulos 

# dtypes: float64(2), int64(5), object(5) 

# memory usage: 83.7+ KB 

  

# ¿Qué buscar en info()? 

# → Columnas con Non-Null Count < total de filas → tienen NULOS 

# → Tipos incorrectos (ej: una fecha como 'object' debe ser datetime) 

