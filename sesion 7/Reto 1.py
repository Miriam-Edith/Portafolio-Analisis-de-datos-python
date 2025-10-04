import pandas as pd

# Datos de calificaciones
data = {
    'Estudiante': ['Ana', 'Ana', 'Ana', 
                   'Luis', 'Luis', 'Luis', 
                   'María', 'María', 'María'],
    'Materia': ['Matemáticas', 'Historia', 'Ciencias', 
                'Matemáticas', 'Historia', 'Ciencias', 
                'Matemáticas', 'Historia', 'Ciencias'],
    'Calificación': [85, 90, 78, 
                     88, 85, 92, 
                     90, 88, 85]
}

# Crear DataFrame
df = pd.DataFrame(data)

# Sumas y promedios
suma_ana = df[df['Estudiante'] == 'Ana']['Calificación'].sum()
prom_ana = df[df['Estudiante'] == 'Ana']['Calificación'].mean()

suma_luis = df[df['Estudiante'] == 'Luis']['Calificación'].sum()
prom_luis = df[df['Estudiante'] == 'Luis']['Calificación'].mean()

suma_maria = df[df['Estudiante'] == 'María']['Calificación'].sum()
prom_maria = df[df['Estudiante'] == 'María']['Calificación'].mean()

# Calificación más alta y más baja
max_cal = df['Calificación'].max()
min_cal = df['Calificación'].min()

# Mostrar resultados
print(f"Suma y promedio de calificaciones de Ana: {suma_ana} y {prom_ana:.2f}")
print(f"Suma y promedio de calificaciones de Luis: {suma_luis} y {prom_luis:.2f}")
print(f"Suma y promedio de calificaciones de María: {suma_maria} y {prom_maria:.2f}")
print(f"Calificación más alta en el DataFrame: {max_cal}")
print(f"Calificación más baja en el DataFrame: {min_cal}")
