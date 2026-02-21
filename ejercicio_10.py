
# Ejercicio 10: Datos meteorológicos desde diccionario 

import pandas as pd 

  

clima_dict = { 

    'Ciudad':        ['Bogotá','Medellín','Cali','Cartagena','Manizales'], 

    'Temp_Promedio': [14.0, 22.0, 25.0, 28.0, 17.5], 

    'Precipitación': [793, 1550, 1000, 990, 2200], 

    'Humedad_%':     [79, 68, 67, 83, 82], 

    'Altitud_msnm':  [2600, 1495, 1000, 2, 2160], 

} 

  

df_clima = pd.DataFrame(clima_dict) 

  

print('===== DATOS METEOROLÓGICOS COLOMBIA =====') 

print(df_clima.to_string(index=False)) 

  

# Filtrar ciudades cálidas (temp > 20°C) 

calidas = df_clima[df_clima['Temp_Promedio'] > 20] 

print('\n===== CIUDADES CÁLIDAS (>20°C) =====') 

print(calidas[['Ciudad','Temp_Promedio','Altitud_msnm']].to_string(index=False)) 

