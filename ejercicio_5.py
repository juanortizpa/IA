
# Ejercicio 5: Perfil de usuario con diccionarios 

usuario = { 

    'nombre': 'Carlos', 

    'apellido': 'Ramírez', 

    'edad': 23, 

    'email': 'carlos.ramirez@email.com', 

    'ciudad': 'Bogotá' 

} 

  

# Agregar nuevo campo 

usuario['activo'] = True 

print('Campo activo agregado.') 

  

# Modificar la ciudad 

usuario['ciudad'] = 'Medellín' 

print('Ciudad actualizada a Medellín.') 

  

# Mostrar el perfil completo 

print('\n===== PERFIL DE USUARIO =====') 

for campo, valor in usuario.items(): 

    print(f'  {campo.capitalize():12s}: {valor}') 

  

# Verificar si un campo existe 

print(f'\n¿Tiene teléfono? {"sí" if "telefono" in usuario else "no"}') 

