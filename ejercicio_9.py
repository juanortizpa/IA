
# Ejercicio 9: Ventas mensuales desde diccionario 

import pandas as pd 

  

ventas_dict = { 

    'Mes':        ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio'], 

    'Unidades':   [120, 98, 145, 132, 160, 178], 

    'Precio_Unit':[85000, 85000, 87000, 87000, 90000, 90000], 

} 

  

df_ventas = pd.DataFrame(ventas_dict) 

  

# Calcular ventas totales (columna calculada) 

df_ventas['Total_Ventas'] = df_ventas['Unidades'] * df_ventas['Precio_Unit'] 

  

print('===== REPORTE DE VENTAS ENERO-JUNIO =====') 

print(df_ventas.to_string(index=False)) 

  

# Resumen 

print('\n===== RESUMEN =====') 

print(f'Unidades totales vendidas: {df_ventas["Unidades"].sum():,}') 

print(f'Mes con más ventas:        {df_ventas.loc[df_ventas["Total_Ventas"].idxmax(), "Mes"]}') 

print(f'Ingresos totales:          ${df_ventas["Total_Ventas"].sum():,.0f}') 

