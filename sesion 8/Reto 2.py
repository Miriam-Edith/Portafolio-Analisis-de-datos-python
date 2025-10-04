import pandas as pd
import numpy as np

# ------------- Generar datos (siguiendo tu esquema) -------------
np.random.seed(0)
fechas_trafico = pd.date_range(start='2024-07-01', periods=30, freq='D')
horas_trafico = ['08:00', '17:00']
zonas_trafico = ['Centro', 'Norte', 'Sur', 'Este', 'Oeste']

df_trafico = pd.DataFrame({
    'fecha': np.tile(fechas_trafico, len(horas_trafico) * len(zonas_trafico)),
    'hora': np.repeat(horas_trafico * len(fechas_trafico), len(zonas_trafico)),
    'zona': np.tile(zonas_trafico, len(fechas_trafico) * len(horas_trafico)),
    'vehiculos': np.random.randint(100, 500, size=(len(fechas_trafico) * len(horas_trafico) * len(zonas_trafico)))
})

df_meteorologico = pd.DataFrame({
    'fecha': fechas_trafico,
    'temperatura': np.random.uniform(25, 35, size=len(fechas_trafico)),
    'precipitacion': np.random.uniform(0, 10, size=len(fechas_trafico))
})

# ------------- 1) Ordenar df_trafico por fecha y hora -------------
df_trafico['fecha'] = pd.to_datetime(df_trafico['fecha'])
df_trafico_sorted = df_trafico.sort_values(by=['fecha', 'hora']).reset_index(drop=True)

# ------------- 2) Transformar/limpiar -------------
# Crear columna con vehículos en miles (más legible)
df_trafico_sorted['vehiculos_miles'] = (df_trafico_sorted['vehiculos'] / 1000).round(3)

# Limpiar espacios en 'zona' por si hay (strip)
df_trafico_sorted['zona'] = df_trafico_sorted['zona'].astype(str).str.strip()

# Mostrar primeras filas del tráfico ordenado
print("Primeras filas de df_trafico ordenado y transformado:")
print(df_trafico_sorted.head(), "\n")

# ------------- 3) Combinar con df_meteorologico por fecha -------------
# Asegurarnos que 'fecha' en df_meteorologico sea datetime
df_meteorologico['fecha'] = pd.to_datetime(df_meteorologico['fecha'])
df_combined = df_trafico_sorted.merge(df_meteorologico, on='fecha', how='left')

print("Primeras filas del dataframe combinado (tráfico + meteorología):")
print(df_combined.head(), "\n")

# ------------- 4) Agrupar por zona y hora -------------
# Agrupación para promedio de vehículos y máxima temperatura por zona y hora
df_zone_hour_stats = df_combined.groupby(['zona', 'hora']).agg(
    vehiculos_promedio=('vehiculos', 'mean'),
    vehiculos_miles_promedio=('vehiculos_miles', 'mean'),
    temperatura_maxima=('temperatura', 'max'),
    precipitacion_promedio=('precipitacion', 'mean'),
    conteo_registros=('vehiculos', 'count')
).reset_index()

# Redondear números para mejor visualización
df_zone_hour_stats[['vehiculos_promedio', 'vehiculos_miles_promedio', 'temperatura_maxima', 'precipitacion_promedio']] = \
    df_zone_hour_stats[['vehiculos_promedio', 'vehiculos_miles_promedio', 'temperatura_maxima', 'precipitacion_promedio']].round(3)

print("Estadísticas por zona y hora:")
print(df_zone_hour_stats.sort_values(['vehiculos_promedio'], ascending=False).head(12), "\n")

# ------------- 5) Vehículos promedio en función de la precipitación -------------
# Crear bins para precipitación (ej.: 4 categorías)
bins = [0, 2.5, 5, 7.5, 10]
labels = ['Baja (0-2.5)', 'Moderada (2.5-5)', 'Alta (5-7.5)', 'Muy alta (7.5-10)']
df_combined['precip_bin'] = pd.cut(df_combined['precipitacion'], bins=bins, labels=labels, include_lowest=True)

df_precip_stats = df_combined.groupby('precip_bin').agg(
    vehiculos_promedio=('vehiculos', 'mean'),
    vehiculos_miles_promedio=('vehiculos_miles', 'mean'),
    registros=('vehiculos', 'count'),
    precipitacion_promedio=('precipitacion', 'mean')
).reset_index()

df_precip_stats[['vehiculos_promedio', 'vehiculos_miles_promedio', 'precipitacion_promedio']] = \
    df_precip_stats[['vehiculos_promedio', 'vehiculos_miles_promedio', 'precipitacion_promedio']].round(3)

print("Promedio de vehículos según rango de precipitación:")
print(df_precip_stats, "\n")

# ------------- 6) Correlación entre precipitación y vehiculos -------------
corr_precip_veh = df_combined['vehiculos'].corr(df_combined['precipitacion'])
corr_precip_veh_miles = df_combined['vehiculos_miles'].corr(df_combined['precipitacion'])

print(f"Correlación Pearson entre precipitacion y vehiculos: {corr_precip_veh:.4f}")
print(f"Correlación Pearson entre precipitacion y vehiculos_miles: {corr_precip_veh_miles:.4f}\n")

# ------------- 7) Resultados adicionales útiles -------------
# Top 5 (zona,hora) con mayor tráfico promedio
top_zonas = df_zone_hour_stats.sort_values('vehiculos_promedio', ascending=False).head(5)
print("Top 5 zonas+hora con mayor tráfico promedio:")
print(top_zonas, "\n")

# Guardar resultados en variables (DataFrames finales)
resultado_zone_hour = df_zone_hour_stats.copy()
resultado_precip = df_precip_stats.copy()

# Si quieres, los puedes exportar a CSV:
# resultado_zone_hour.to_csv("zone_hour_stats.csv", index=False)
# resultado_precip.to_csv("precip_vs_vehiculos.csv", index=False)

print("Script finalizado. DataFrames de interés:\n- resultado_zone_hour (promedios por zona/hora)\n- resultado_precip (promedio por rango de precipitación)\n")
