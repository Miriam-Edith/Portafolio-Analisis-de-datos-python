# 📚 Sistema de Gestión de Cursos en Python

# ========================================
# SOLUCIÓN BÁSICA - 3 Cursos
# ========================================

print("=" * 80)
print("📚 INFORMACIÓN DE CURSOS - VERSIÓN BÁSICA")
print("=" * 80)

# Curso 1: Introducción a Python
curso1_nombre = "Introducción a Python"
curso1_codigo = 101
curso1_duracion = 45.5
curso1_disponible = True

# Curso 2: Desarrollo Web con Django
curso2_nombre = "Desarrollo Web con Django"
curso2_codigo = 102
curso2_duracion = 60.0
curso2_disponible = True

# Curso 3: Machine Learning Avanzado
curso3_nombre = "Machine Learning Avanzado"
curso3_codigo = 103
curso3_duracion = 80.5
curso3_disponible = False

# Imprimir información de cada curso
print(f"Curso: {curso1_nombre} - Código: {curso1_codigo} - Duración: {curso1_duracion} horas - Disponible: {curso1_disponible}")
print()
print(f"Curso: {curso2_nombre} - Código: {curso2_codigo} - Duración: {curso2_duracion} horas - Disponible: {curso2_disponible}")
print()
print(f"Curso: {curso3_nombre} - Código: {curso3_codigo} - Duración: {curso3_duracion} horas - Disponible: {curso3_disponible}")
print()

# ========================================
# 🧮 DESAFÍO ADICIONAL - Estructura Mejorada
# ========================================

print("\n" + "=" * 80)
print("🚀 VERSIÓN MEJORADA - Usando Diccionarios y Listas")
print("=" * 80)

# Lista de cursos usando diccionarios para mejor organización
cursos = [
    {
        "nombre": "Introducción a Python",
        "codigo": 101,
        "duracion": 45.5,
        "disponible": True,
        "instructor": "Ana García",
        "nivel": "Principiante"
    },
    {
        "nombre": "Desarrollo Web con Django",
        "codigo": 102,
        "duracion": 60.0,
        "disponible": True,
        "instructor": "Carlos Mendoza",
        "nivel": "Intermedio"
    },
    {
        "nombre": "Machine Learning Avanzado",
        "codigo": 103,
        "duracion": 80.5,
        "disponible": False,
        "instructor": "Laura Martínez",
        "nivel": "Avanzado"
    },
    {
        "nombre": "Análisis de Datos con Pandas",
        "codigo": 104,
        "duracion": 55.0,
        "disponible": True,
        "instructor": "Roberto Silva",
        "nivel": "Intermedio"
    },
    {
        "nombre": "Desarrollo de APIs REST",
        "codigo": 105,
        "duracion": 40.0,
        "disponible": True,
        "instructor": "María López",
        "nivel": "Intermedio"
    }
]

# Función para imprimir información de un curso
def imprimir_curso(curso):
    disponibilidad = "✅ Sí" if curso["disponible"] else "❌ No"
    print(f"Curso: {curso['nombre']} - Código: {curso['codigo']} - Duración: {curso['duracion']} horas - Disponible: {curso['disponible']}")
    print(f"   👨‍🏫 Instructor: {curso['instructor']} | 📊 Nivel: {curso['nivel']} | {disponibilidad}")
    print()

# Imprimir todos los cursos
for curso in cursos:
    imprimir_curso(curso)

# ========================================
# 📊 ESTADÍSTICAS ADICIONALES
# ========================================

print("=" * 80)
print("📊 ESTADÍSTICAS GENERALES")
print("=" * 80)

total_cursos = len(cursos)
cursos_disponibles = sum(1 for curso in cursos if curso["disponible"])
duracion_total = sum(curso["duracion"] for curso in cursos)
duracion_promedio = duracion_total / total_cursos

print(f"📚 Total de cursos: {total_cursos}")
print(f"✅ Cursos disponibles: {cursos_disponibles}")
print(f"❌ Cursos no disponibles: {total_cursos - cursos_disponibles}")
print(f"⏱️  Duración total: {duracion_total} horas")
print(f"📈 Duración promedio: {duracion_promedio:.2f} horas")

# ========================================
# 🔍 BÚSQUEDA Y FILTRADO
# ========================================

print("\n" + "=" * 80)
print("🔍 FILTROS Y BÚSQUEDAS")
print("=" * 80)

# Mostrar solo cursos disponibles
print("✅ CURSOS DISPONIBLES PARA INSCRIPCIÓN:\n")
for curso in cursos:
    if curso["disponible"]:
        print(f"  • {curso['nombre']} ({curso['codigo']}) - {curso['duracion']} horas - Nivel: {curso['nivel']}")

print("\n" + "-" * 80)

# Mostrar cursos por nivel
print("\n📊 CURSOS POR NIVEL:\n")
niveles = {}
for curso in cursos:
    nivel = curso["nivel"]
    if nivel not in niveles:
        niveles[nivel] = []
    niveles[nivel].append(curso["nombre"])

for nivel, lista_cursos in niveles.items():
    print(f"{nivel}:")
    for nombre in lista_cursos:
        print(f"  • {nombre}")
    print()

print("=" * 80)
print("🎉 ¡Programa completado exitosamente!")
print("=" * 80)