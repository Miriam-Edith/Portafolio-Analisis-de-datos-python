import pandas as pd

# Diccionario con datos
datos = {
    "Marketing": 32000, 
    "Ventas": 45000, 
    "Desarrollo de Producto": 62000, 
    "Soporte Técnico": 25000, 
    "Recursos Humanos": 15000, 
    "IT": 50000,
    "Operaciones": 47000,
    "Investigación y Desarrollo": 55000
}

# Crear serie
gastos_mensuales = pd.Series(datos)

# ---------------- Información básica ----------------
print("Tamaño de la serie:", gastos_mensuales.size)
print("Tipo de datos:", gastos_mensuales.dtype)
print("Divisiones incluidas:", gastos_mensuales.index.tolist())

# ---------------- Indexación ----------------
print("\nGastos de Ventas, IT e Investigación y Desarrollo:")
print(gastos_mensuales[["Ventas","IT","Investigación y Desarrollo"]])

print("\nGastos desde Marketing hasta Recursos Humanos:")
print(gastos_mensuales["Marketing":"Recursos Humanos"])

print("\nGastos desde Desarrollo de Producto hasta Operaciones:")
print(gastos_mensuales["Desarrollo de Producto":"Operaciones"])

print("\nGastos desde Soporte Técnico hasta la última división:")
print(gastos_mensuales["Soporte Técnico":])

# ---------------- Desafío adicional ----------------
print("\nGasto total de la empresa:", gastos_mensuales.sum())
print("Gasto promedio de la empresa:", gastos_mensuales.mean())
print("División con mayor gasto:", gastos_mensuales.idxmax(), "-", gastos_mensuales.max())
print("División con menor gasto:", gastos_mensuales.idxmin(), "-", gastos_mensuales.min())
