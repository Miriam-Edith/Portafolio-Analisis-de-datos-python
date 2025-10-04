import pandas as pd
import numpy as np

# Simular datos de encuesta
data = {
    'ID_Cliente': [101, 102, 103, 104, 105, 106],
    'Fecha_Encuesta': ['2023-01-01', '2023-01-02', np.nan, '2023-01-04', '2023-01-05', '2023-01-06'],
    'Puntuacion_Satisfaccion': [5, 4, 3, np.nan, 5, 4],  # Escala de 1 a 5
    'Comentarios': ['Todo excelente', np.nan, 'Buen servicio', 'Regular', np.nan, 'Muy bueno']
}

df = pd.DataFrame(data)

print("----- Conteo de NaNs por columna -----")
print(df.isna().sum())

print("\n----- Conteo de NaNs por fila -----")
print(df.isna().sum(axis=1))

# Eliminar filas incompletas (Fecha_Encuesta o Puntuacion_Satisfaccion)
df_clean = df.dropna(subset=["Fecha_Encuesta", "Puntuacion_Satisfaccion"]).copy()

# Reemplazar comentarios faltantes
df_clean["Comentarios"] = df_clean["Comentarios"].fillna("Sin comentarios")

# Reindexar
df_clean = df_clean.reset_index(drop=True)

# Estandarizar nombres de columnas
df_clean.columns = [col.lower().replace(" ", "_") for col in df_clean.columns]

# Renombrar columna específica
df_clean = df_clean.rename(columns={"puntuacion_satisfaccion": "calificacion"})

print("\n----- DataFrame Final -----")
print(df_clean)
