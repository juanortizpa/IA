
import pandas as pd 

  

# Diccionario: clave = nombre de columna, valor = lista de datos 

datos = { 

    'Ciudad':     ['Bogotá', 'Medellín', 'Cali', 'Barranquilla'], 

    'Población':  [7181469, 2508452, 2227642, 1234890], 

    'Área_km2':   [1587, 382, 564, 154], 

    'Temperatura':[14.0, 22.0, 25.0, 27.5] 

} 

  

df_ciudades = pd.DataFrame(datos) 

  

print(df_ciudades) 

print(df_ciudades.dtypes)  # Tipos de datos de cada columna 

