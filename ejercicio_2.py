
# Ejercicio 2: Temperaturas semanales con tuplas 
dias = ('Lunes', 'Martes', 'Miércoles', 'Jueves', 
        'Viernes', 'Sábado', 'Domingo')
temperaturas = (28.5, 30.2, 27.8, 31.0, 29.5, 32.4, 26.3) 

  
# Cálculos usando funciones nativas 
temp_max = max(temperaturas) 
temp_min = min(temperaturas) 
temp_prom = sum(temperaturas) / len(temperaturas) 
  
# Encontrar el día de la temperatura máxima 
indice_max = temperaturas.index(temp_max) 
dia_mas_caliente = dias[indice_max] 

  
# Mostrar resultados 
print('===== REPORTE SEMANAL DE TEMPERATURAS =====') 
for i in range(len(dias)): 
    print(f'{dias[i]:12s}: {temperaturas[i]}°C') 
print('-------------------------------------------') 
print(f'Temperatura Máxima: {temp_max}°C ({dia_mas_caliente})') 
print(f'Temperatura Mínima: {temp_min}°C') 
print(f'Promedio Semanal:   {temp_prom:.2f}°C') 

