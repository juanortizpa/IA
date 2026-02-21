
# Ejercicio 3: Gestión de calificaciones con listas 

calificaciones = [3.5, 4.2, 2.8, 4.0, 3.7] 

  

print('Calificaciones iniciales:', calificaciones) 

  

# Agregar una nueva nota 

nueva_nota = 4.5 

calificaciones.append(nueva_nota) 

print(f'Después de agregar {nueva_nota}:', calificaciones) 

  

# Cálculos 

promedio = sum(calificaciones) / len(calificaciones) 

nota_alta = max(calificaciones) 

nota_baja = min(calificaciones) 

  

# Ordenar para mostrar de mayor a menor 

calificaciones_ordenadas = sorted(calificaciones, reverse=True) 

  

# Mostrar resultados 

print('\n===== REPORTE DE CALIFICACIONES =====') 

print(f'Notas (mayor a menor): {calificaciones_ordenadas}') 

print(f'Nota más alta:  {nota_alta}') 

print(f'Nota más baja:  {nota_baja}') 

print(f'Promedio:       {promedio:.2f}') 

print(f'Estado:         {"APROBADO ✓" if promedio >= 3.0 else "REPROBADO ✗"}') 

