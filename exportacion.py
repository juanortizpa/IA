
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


# ── Valores nulos ──────────────────────────────── 

df.isnull().sum()          # Nulos por columna 

df.isnull().sum() / len(df) * 100  # % de nulos por columna 

df.notnull().sum()         # No-nulos por columna 

  

# ── Valores únicos ─────────────────────────────── 

df['Sex'].unique()         # array(['male', 'female']) 

df['Pclass'].nunique()     # 3 (número de valores únicos) 

df['Embarked'].value_counts()   # Frecuencia de cada valor 

  

# ── Acceso a columnas ──────────────────────────── 

df['Age']                  # Serie de la columna Age 

df[['Name', 'Age', 'Survived']]  # Sub-DataFrame 

  

# ── Filtros ────────────────────────────────────── 

mujeres = df[df['Sex'] == 'female'] 

sobrevivientes = df[df['Survived'] == 1] 

primera_clase = df[df['Pclass'] == 1] 

  

# Filtro combinado (& = AND, | = OR) 

mujeres_1ra = df[(df['Sex'] == 'female') & (df['Pclass'] == 1)] 

  

# ── Seleccionar columnas específicas ───────────── 

df[['Name', 'Age', 'Survived']].head() 

  

# ── Ordenar ────────────────────────────────────── 

df.sort_values('Age', ascending=False).head()  # Mayor a menor 

df.sort_values(['Pclass', 'Age']).head()        # Múltiples columnas 

  

# ── Agrupar y resumir ───────────────────────────── 

df.groupby('Sex')['Survived'].mean()     # Tasa supervivencia por género 

df.groupby('Pclass')['Survived'].mean()  # Tasa por clase 

  

# ── Estadísticas individuales ──────────────────── 

df['Age'].mean()    # Media 

df['Age'].median()  # Mediana 

df['Age'].std()     # Desviación estándar 

df['Fare'].max()    # Máximo 

df['Fare'].min()    # Mínimo 

df['Age'].quantile(0.75)  # Percentil 75 

  

# ── Ejemplo completo de análisis rápido ────────── 

print('=== ANÁLISIS RÁPIDO TITANIC ===') 

print(f'Total pasajeros:    {len(df)}') 

print(f'Supervivientes:     {df["Survived"].sum()} ({df["Survived"].mean()*100:.1f}%)') 

print(f'Edad promedio:      {df["Age"].mean():.1f} años') 

print(f'Pasajeros mujeres:  {len(df[df["Sex"]=="female"])}') 

print(f'Pasajeros hombres:  {len(df[df["Sex"]=="male"])}') 

print(f'\nSupervivencia por género:') 

print(df.groupby('Sex')['Survived'].mean().apply(lambda x: f'{x*100:.1f}%')) 

