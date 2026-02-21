
# Ejercicio 7: DataFrame de productos desde listas 

import pandas as pd 

  

productos = [ 

    [101, 'Laptop HP',     'Tecnología',  2500000, 5], 

    [102, 'Mouse Logitech','Tecnología',    45000, 30], 

    [103, 'Silla Gamer',   'Muebles',      450000, 8], 

    [104, 'Cuaderno',      'Papelería',      8500, 50], 

    [105, 'Audífonos Sony','Tecnología',   120000, 15], 

] 

  

df_productos = pd.DataFrame( 

    productos, 

    columns=['ID', 'Nombre', 'Categoria', 'Precio', 'Stock'] 

) 

  

print('===== CATÁLOGO COMPLETO =====') 

print(df_productos.to_string(index=False)) 

  

# Filtrar productos con precio > 100.000 

caros = df_productos[df_productos['Precio'] > 100000] 

print('\n===== PRODUCTOS PRECIO > $100.000 =====') 

print(caros.to_string(index=False)) 

