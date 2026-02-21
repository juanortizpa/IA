
# Ejercicio 1: Datos de un estudiante con tuplas 
# Definimos la tupla con datos del estudiante 
estudiante = ('Ana García', 19, 3, 4.2) 


# Desempaquetado de la tupla 
nombre, edad, semestre, promedio = estudiante 


# Mostramos los datos con etiquetas 
print('===== DATOS DEL ESTUDIANTE =====') 
print(f'Nombre:   {nombre}') 
print(f'Edad:     {edad} años') 
print(f'Semestre: {semestre}') 
print(f'Promedio: {promedio}') 


# También podemos acceder por índice 
print(f'\nAcceso por índice [0]: {estudiante[0]}') 

