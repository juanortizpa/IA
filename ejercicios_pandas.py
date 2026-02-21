
import pandas as pd
import numpy as np

# Verificar versión
print(pd.__version__)


# Lista de listas (cada sublista = una fila) 

datos = [ 

    ['Carlos', 22, 'Ingeniería', 4.1], 

    ['María',  20, 'Sistemas',   3.8], 

    ['Pedro',  23, 'Electrónica',4.5], 

    ['Laura',  21, 'Sistemas',   3.9], 

] 

  

# Crear el DataFrame con nombres de columnas 

df = pd.DataFrame(datos, columns=['Nombre', 'Edad', 'Carrera', 'Promedio']) 

  

print(df) 

print('\nTipo:', type(df)) 

print('Forma (filas, columnas):', df.shape) 

