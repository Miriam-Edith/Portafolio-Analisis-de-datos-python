import pandas as pd

# Datos de proyectos
datos = {
    'Fase Actual': ['Diseño', 'Desarrollo', 'Testing', 'Lanzamiento', 'Mantenimiento'],
    'Costo Estimado': [20000, 50000, 15000, 30000, 10000],
    'Duración Estimada': [30, 90, 15, 20, 60]  # Duración en días
}

# 1. Crear DataFrame con índices personalizados
indices = ["Proyecto A", "Proyecto B", "Proyecto C", "Proyecto D", "Proyecto E"]
proyectos = pd.DataFrame(datos, index=indices)

print("----- DataFrame inicial -----")
print(proyectos)

# 2. Añadir columna 'Riesgo de Retraso'
proyectos["Riesgo de Retraso"] = ["Alto" if x > 50 else "Bajo" for x in proyectos["Duración Estimada"]]

print("\n----- Con Riesgo de Retraso -----")
print(proyectos)

# 3. Actualizar la columna 'Costo Estimado' con nuevos valores
nuevos_costos = [22000, 52000, 18000, 28000, 12000]  # ejemplo de actualización
proyectos["Costo Estimado"] = nuevos_costos

print("\n----- Con Costo Estimado actualizado -----")
print(proyectos)

# 4. Eliminar la columna 'Duración Estimada'
proyectos = proyectos.drop(columns=["Duración Estimada"])

print("\n----- DataFrame final -----")
print(proyectos)
