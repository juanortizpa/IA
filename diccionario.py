
# Crear un diccionario 

producto = { 

    'nombre': 'Laptop HP', 

    'precio': 2500000, 

    'stock': 15, 

    'activo': True, 

    'categorias': ['tecnología', 'computadores'] 

} 

  

# ── Acceder a valores ────────────────────────── 

print(producto['nombre'])          # 'Laptop HP' 

print(producto.get('precio'))      # 2500000 

print(producto.get('color', 'N/A'))  # 'N/A' (default si no existe) 

  

# ── Modificar / Agregar ───────────────────────── 

producto['precio'] = 2300000       # Modifica valor existente 

producto['color'] = 'Plateado'     # Agrega nuevo par 

  

# ── Eliminar ─────────────────────────────────── 

del producto['activo']             # Elimina la clave 'activo' 

valor = producto.pop('stock')      # Elimina y retorna el valor 

  

# ── Consultar ────────────────────────────────── 

print('nombre' in producto)        # True 

print(len(producto))               # Número de pares 

  

# ── Iterar ───────────────────────────────────── 

for clave in producto.keys():      # Solo claves 

    print(clave) 

  

for valor in producto.values():    # Solo valores 

    print(valor) 

  

for clave, valor in producto.items():  # Pares clave-valor 

    print(f'{clave}: {valor}') 

  

# ── Diccionario anidado ────────────────────────── 

empresa = { 

    'nombre': 'TechCorp', 

    'empleados': {'total': 50, 'activos': 48}, 

    'sedes': ['Bogotá', 'Medellín'] 

} 

print(empresa['empleados']['total'])   # 50 

