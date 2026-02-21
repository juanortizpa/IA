
# Ejercicio 6: Inventario con diccionarios 

inventario = { 

    'Laptop':   {'precio': 2500000, 'cantidad': 5}, 

    'Mouse':    {'precio':   45000, 'cantidad': 30}, 

    'Teclado':  {'precio':   80000, 'cantidad': 20}, 

    'Monitor':  {'precio':  750000, 'cantidad': 8}, 

    'Audífonos':{'precio':  120000, 'cantidad': 15}, 

} 

  

print('===== INVENTARIO DE PRODUCTOS =====') 

print(f'{"Producto":<12} {"Precio":>12} {"Cantidad":>10} {"Subtotal":>14}') 

print('-' * 52) 

  

total_inventario = 0 

for producto, datos in inventario.items(): 

    subtotal = datos['precio'] * datos['cantidad'] 

    total_inventario += subtotal 

    print(f'{producto:<12} ${datos["precio"]:>11,} {datos["cantidad"]:>10} ${subtotal:>13,}') 

  

print('-' * 52) 

print(f'{"TOTAL":>36} ${total_inventario:>13,}') 

  

# Producto más caro y mayor stock 

mas_caro = max(inventario, key=lambda x: inventario[x]['precio']) 

mayor_stock = max(inventario, key=lambda x: inventario[x]['cantidad']) 

print(f'\nProducto más caro:      {mas_caro}') 

print(f'Mayor stock en bodega:  {mayor_stock}') 

