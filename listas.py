
# Crear una lista 

frutas = ['manzana', 'banano', 'naranja', 'pera'] 

  

# ── Agregar elementos ────────────────────────── 

frutas.append('uva')         # Agrega al final 

frutas.insert(1, 'mango')    # Agrega en posición 1 

frutas.extend(['kiwi','fresa'])  # Agrega múltiples 

  

# ── Eliminar elementos ───────────────────────── 

frutas.remove('banano')      # Elimina por valor 

eliminado = frutas.pop()     # Elimina y retorna el último 

eliminado2 = frutas.pop(0)   # Elimina y retorna posición 0 

del frutas[1]                # Elimina por índice 

  

# ── Consultar ────────────────────────────────── 

print(len(frutas))           # Longitud 

print('manzana' in frutas)   # True / False 

print(frutas.index('pera'))  # Posición 

print(frutas.count('uva'))   # Cantidad de ocurrencias 

  

# ── Ordenar ──────────────────────────────────── 

frutas.sort()                # Ordena in-place (A-Z) 

frutas.sort(reverse=True)    # Ordena Z-A 

ordenada = sorted(frutas)    # Retorna nueva lista ordenada 

frutas.reverse()             # Invierte el orden 

  

# ── List Comprehension ───────────────────────── 

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 

pares = [n for n in numeros if n % 2 == 0] 

cuadrados = [n**2 for n in numeros] 

print(pares)      # [2, 4, 6, 8, 10] 

print(cuadrados)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100] 

