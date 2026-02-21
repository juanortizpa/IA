
# Ejercicio 8: Notas de estudiantes desde listas 

import pandas as pd 

  

notas = [ 

    ['Ana López',    4.5, 3.8, 4.9], 

    ['Juan Pérez',   3.2, 4.0, 3.7], 

    ['Sara Gómez',   4.8, 4.5, 5.0], 

    ['Luis Mora',    3.0, 2.8, 4.1], 

] 

  

df_notas = pd.DataFrame( 

    notas, 

    columns=['Estudiante', 'Matemáticas', 'Física', 'Programación'] 

) 

  

# Calcular promedio por estudiante (solo columnas numéricas) 

df_notas['Promedio'] = df_notas[['Matemáticas','Física','Programación']].mean(axis=1).round(2) 

  

print('===== NOTAS POR ESTUDIANTE =====') 

print(df_notas.to_string(index=False)) 

  

# Promedio por materia 

print('\n===== PROMEDIO POR MATERIA =====') 

promedios = df_notas[['Matemáticas','Física','Programación']].mean() 

for materia, prom in promedios.items(): 

    print(f'  {materia:14s}: {prom:.2f}') 

