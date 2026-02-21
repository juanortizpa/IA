# Creación de una tupla 
mi_tupla = (10, 20, 30, 40, 50) 


# Tupla con tipos mixtos 
persona = ('Carlos', 25, 'Ingeniero', True) 


# Tupla de un solo elemento (nota la coma obligatoria) 
un_elemento = (42,) 


# Acceso por índice (empieza en 0) 
print(mi_tupla[0])    # Output: 10 
print(persona[1])     # Output: 25 


# Slicing (rebanado) 
print(mi_tupla[1:4])  # Output: (20, 30, 40) 


# Longitud 
print(len(mi_tupla))  # Output: 5 


# Iterar sobre una tupla 
for elemento in persona: 
    print(elemento) 


# Métodos útiles 
print(mi_tupla.count(20))  # Cuenta ocurrencias: 1 
print(mi_tupla.index(30))  # Posición del elemento: 2 

