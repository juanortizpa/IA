
# Ejercicio 4: List Comprehension con números 

numeros = list(range(1, 21))  # [1, 2, 3, ..., 20] 

  

# Usando list comprehension 

pares     = [n for n in numeros if n % 2 == 0] 

impares   = [n for n in numeros if n % 2 != 0] 

mult_de_3 = [n for n in numeros if n % 3 == 0] 

  

# También: cuadrados solo de los números pares 

cuad_pares = [n**2 for n in numeros if n % 2 == 0] 

  

# Mostrar resultados 

print('===== CLASIFICACIÓN DE NÚMEROS DEL 1 AL 20 =====') 

print(f'Números:           {numeros}') 

print(f'Pares ({len(pares)}):      {pares}') 

print(f'Impares ({len(impares)}):    {impares}') 

print(f'Múltiplos de 3:    {mult_de_3}') 

print(f'Cuadrados pares:   {cuad_pares}') 

