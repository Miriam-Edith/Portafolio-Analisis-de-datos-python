import pandas as pd
import numpy as np
from datetime import datetime

# Crear un DataFrame con datos sucios
def create_dirty_data(num_rows):
    np.random.seed(0)  # Para reproducibilidad

    # Generar datos aleatorios para cada columna
    nombres = [f'Nombre_{i}' for i in range(num_rows)]
    edades = np.random.choice(['25', '30', '22', '27', '31 años', '19', 'not available', ''], num_rows)
    ciudades = np.random.choice(['Tokio', 'Moscú', 'Londres', 'París ', 'Sídney', 'Ciudad de México', '   ', '', 'Moscú   '], num_rows)
    puntuaciones = np.random.choice(['85', '88', '90.5', '95', '82', 'setenta y ocho', '', 'NaN'], num_rows)
    ocupaciones = np.random.choice(['Estudiante', 'Ingeniero', 'Estudiante', 'Doctor', 'Arquitecto', 'Estudiante ', ''], num_rows)
    fechas = np.random.choice(['2021-01-01', '2021-02-01', 'not available', '2021-04-01', '2021-05-01', '2021/06/01', '01-07-2021'], num_rows)
    precios = np.random.choice(['100.50', '200', 'not a number', '150.75', '200.00', '250.10', '', 'NaN'], num_rows)
    cantidades = np.random.choice(['1', 'two', '3', '4', 'five', '6', '', 'NaN'], num_rows)

    df = pd.DataFrame({
        'Nombre': nombres,
        'Edad': edades,
        'Ciudad': ciudades,
        'Puntuación': puntuaciones,
        'Ocupación': ocupaciones,
        'Fecha de Compra': fechas,
        'Precio Unitario': precios,
        'Cantidad': cantidades
    })

    return df

# Crear el dataframe
df_dirty = create_dirty_data(250)

# -------------------------------
# 🔹 1. Conversión de datos
# -------------------------------

# Convertir 'Edad' quitando texto no numérico
df_dirty['Edad'] = pd.to_numeric(df_dirty['Edad'].str.replace(' años', '', regex=False), errors='coerce')

# Convertir 'Puntuación'
df_dirty['Puntuación'] = pd.to_numeric(df_dirty['Puntuación'], errors='coerce')

# Convertir 'Precio Unitario'
df_dirty['Precio Unitario'] = pd.to_numeric(df_dirty['Precio Unitario'], errors='coerce')

# Convertir 'Cantidad'
# Primero reemplazamos palabras por números
reemplazos_cantidad = {'two': '2', 'five': '5'}
df_dirty['Cantidad'] = df_dirty['Cantidad'].replace(reemplazos_cantidad)
df_dirty['Cantidad'] = pd.to_numeric(df_dirty['Cantidad'], errors='coerce')

# Convertir 'Fecha de Compra'
df_dirty['Fecha de Compra'] = pd.to_datetime(df_dirty['Fecha de Compra'], errors='coerce')

# -------------------------------
# 🔹 2. Limpieza de espacios
# -------------------------------
df_dirty['Nombre'] = df_dirty['Nombre'].str.strip()
df_dirty['Ciudad'] = df_dirty['Ciudad'].str.strip()
df_dirty['Ocupación'] = df_dirty['Ocupación'].str.strip()

# Reemplazar vacíos por "Desconocida"
df_dirty['Ciudad'].replace('', 'Desconocida', inplace=True)
df_dirty['Ocupación'].replace('', 'Desconocida', inplace=True)

# -------------------------------
# 🔹 3. Llenado de NaN
# -------------------------------
for col in ['Edad', 'Puntuación', 'Precio Unitario', 'Cantidad']:
    df_dirty[col].fillna(df_dirty[col].median(), inplace=True)

df_dirty['Ciudad'].fillna('Desconocida', inplace=True)
df_dirty['Ocupación'].fillna('Desconocida', inplace=True)

# Fechas vacías -> fecha actual
df_dirty['Fecha de Compra'].fillna(pd.Timestamp(datetime.now().date()), inplace=True)

# -------------------------------
# 🔹 4. Mostrar resultado final
# -------------------------------
print(df_dirty.head(20))
print("\nTipos de datos después de la limpieza:\n", df_dirty.dtypes)
