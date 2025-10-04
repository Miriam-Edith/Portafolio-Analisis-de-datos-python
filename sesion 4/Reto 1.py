# Calculadora de Tiempo Promedio en Redes Sociales
# Usando funciones y lambdas

print("=" * 70)
print("CALCULADORA DE TIEMPO EN REDES SOCIALES")
print("=" * 70)
print()

# 1. Crear lista de tiempos en horas durante una semana
# Ejemplo: Lunes, Martes, Miercoles, Jueves, Viernes, Sabado, Domingo
tiempos_semana = [2, 1.5, 2.5, 3, 1, 4, 2.5]

print("Tiempos registrados durante la semana (en horas):")
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
for i, tiempo in enumerate(tiempos_semana):
    print(f"  {dias[i]}: {tiempo} horas")
print()

# 2. Definir funcion para calcular tiempo promedio diario
def calcular_promedio_diario(lista_tiempos):
    """
    Calcula el tiempo promedio diario en redes sociales
    
    Args:
        lista_tiempos: Lista con tiempos en horas
    
    Returns:
        Promedio de tiempo, 0 si la lista esta vacia
    """
    # Manejar listas vacias
    if len(lista_tiempos) == 0:
        return 0
    
    # Calcular promedio usando sum() y len()
    total = sum(lista_tiempos)
    promedio = total / len(lista_tiempos)
    
    return promedio

# 3. Llamar a la funcion y mostrar resultado
promedio_horas = calcular_promedio_diario(tiempos_semana)
print(f"El tiempo promedio diario en redes sociales es de {promedio_horas:.2f} horas.")
print()

# 4. Definir funcion lambda para convertir horas a minutos
horas_a_minutos = lambda horas: horas * 60

# Convertir y mostrar en minutos
promedio_minutos = horas_a_minutos(promedio_horas)
print(f"El tiempo promedio diario en redes sociales es de {promedio_minutos:.2f} minutos por dia.")
print()

# ========================================
# DESAFIO ADICIONAL - CONVERSIONES Y MULTIPLES USUARIOS
# ========================================

print("=" * 70)
print("DESAFIO ADICIONAL - CONVERSIONES Y MULTIPLES USUARIOS")
print("=" * 70)
print()

# Funciones lambda para diferentes conversiones de tiempo
minutos_a_horas = lambda minutos: minutos / 60
segundos_a_horas = lambda segundos: segundos / 3600
horas_a_segundos = lambda horas: horas * 3600
minutos_a_segundos = lambda minutos: minutos * 60
segundos_a_minutos = lambda segundos: segundos / 60

print("1. CONVERSIONES DE TIEMPO")
print("-" * 70)
print(f"Promedio en horas: {promedio_horas:.2f} horas")
print(f"Promedio en minutos: {horas_a_minutos(promedio_horas):.2f} minutos")
print(f"Promedio en segundos: {horas_a_segundos(promedio_horas):.2f} segundos")
print()

# Ejemplo: convertir desde minutos
tiempo_en_minutos = 150
print(f"Si alguien pasa {tiempo_en_minutos} minutos al dia:")
print(f"  - En horas: {minutos_a_horas(tiempo_en_minutos):.2f} horas")
print(f"  - En segundos: {minutos_a_segundos(tiempo_en_minutos):.0f} segundos")
print()

# Ejemplo: convertir desde segundos
tiempo_en_segundos = 7200
print(f"Si alguien pasa {tiempo_en_segundos} segundos al dia:")
print(f"  - En horas: {segundos_a_horas(tiempo_en_segundos):.2f} horas")
print(f"  - En minutos: {segundos_a_minutos(tiempo_en_segundos):.0f} minutos")
print()

# Multiple usuarios con diferentes patrones
print("2. ANALISIS DE MULTIPLES USUARIOS")
print("-" * 70)

usuarios = {
    "Ana": [2, 1.5, 2.5, 3, 1, 4, 2.5],
    "Carlos": [3, 3.5, 4, 2.5, 3, 5, 4],
    "Laura": [1, 0.5, 1.5, 1, 0.5, 2, 1.5],
    "Pedro": [4, 3.5, 5, 4.5, 3, 6, 5]
}

print("Promedios por usuario:")
print()

# Diccionario para almacenar promedios
promedios_usuarios = {}

for nombre, tiempos in usuarios.items():
    promedio = calcular_promedio_diario(tiempos)
    promedios_usuarios[nombre] = promedio
    
    print(f"  {nombre}:")
    print(f"    - Promedio: {promedio:.2f} horas/dia")
    print(f"    - En minutos: {horas_a_minutos(promedio):.2f} minutos/dia")
    print(f"    - Total semanal: {sum(tiempos):.2f} horas")
    print()

# Encontrar usuario con mayor y menor uso
usuario_mayor = max(promedios_usuarios, key=promedios_usuarios.get)
usuario_menor = min(promedios_usuarios, key=promedios_usuarios.get)

print("3. ESTADISTICAS GENERALES")
print("-" * 70)
print(f"Usuario con mayor uso: {usuario_mayor} ({promedios_usuarios[usuario_mayor]:.2f} horas/dia)")
print(f"Usuario con menor uso: {usuario_menor} ({promedios_usuarios[usuario_menor]:.2f} horas/dia)")

# Calcular promedio general de todos los usuarios
promedio_general = sum(promedios_usuarios.values()) / len(promedios_usuarios)
print(f"Promedio general entre todos los usuarios: {promedio_general:.2f} horas/dia")
print()

# Funcion para clasificar el uso
def clasificar_uso(horas):
    """Clasifica el nivel de uso segun horas promedio"""
    if horas < 2:
        return "Bajo"
    elif horas < 4:
        return "Moderado"
    else:
        return "Alto"

print("4. CLASIFICACION DE USUARIOS")
print("-" * 70)
for nombre, promedio in promedios_usuarios.items():
    clasificacion = clasificar_uso(promedio)
    print(f"  {nombre}: {clasificacion} uso ({promedio:.2f} horas/dia)")
print()

# Funcion lambda para calcular tiempo total semanal
tiempo_semanal = lambda lista: sum(lista)

print("5. TIEMPOS TOTALES SEMANALES")
print("-" * 70)
for nombre, tiempos in usuarios.items():
    total = tiempo_semanal(tiempos)
    print(f"  {nombre}: {total:.2f} horas/semana ({horas_a_minutos(total):.0f} minutos)")
print()

# Funcion avanzada: calcular proyeccion mensual y anual
def proyectar_tiempo(promedio_diario):
    """Proyecta el tiempo de uso a periodos mas largos"""
    mensual = promedio_diario * 30
    anual = promedio_diario * 365
    return {
        "mensual_horas": mensual,
        "mensual_dias": mensual / 24,
        "anual_horas": anual,
        "anual_dias": anual / 24
    }

print("6. PROYECCIONES DE TIEMPO (Ejemplo con Ana)")
print("-" * 70)
proyeccion = proyectar_tiempo(promedios_usuarios["Ana"])
print(f"Si Ana mantiene su promedio de {promedios_usuarios['Ana']:.2f} horas/dia:")
print(f"  - En un mes: {proyeccion['mensual_horas']:.2f} horas ({proyeccion['mensual_dias']:.2f} dias)")
print(f"  - En un año: {proyeccion['anual_horas']:.2f} horas ({proyeccion['anual_dias']:.2f} dias)")
print()

# Comparacion con actividades diarias
print("7. COMPARACION CON OTRAS ACTIVIDADES")
print("-" * 70)
horas_dormir = 8
horas_trabajo = 8

for nombre, promedio in promedios_usuarios.items():
    porcentaje_dia = (promedio / 24) * 100
    print(f"  {nombre}: {promedio:.2f} horas/dia = {porcentaje_dia:.1f}% del dia")
    print(f"    - Equivale a {(promedio/horas_dormir)*100:.1f}% del tiempo de dormir")
    print(f"    - Equivale a {(promedio/horas_trabajo)*100:.1f}% del tiempo de trabajo")
    print()

print("=" * 70)
print("ANALISIS COMPLETADO")
print("=" * 70)