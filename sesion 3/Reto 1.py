# Sistema de Gestión de Reservaciones para Restaurante
# Usando listas de tuplas

print("=" * 60)
print("SISTEMA DE RESERVACIONES - RESTAURANTE LA BUENA MESA")
print("=" * 60)
print()

# 1. Definir lista de tuplas para las reservaciones
# Cada tupla contiene: (nombre_cliente, cantidad_personas)
reservaciones = []

# 2. Añadir al menos 5 reservaciones
reservaciones.append(("Mario Gonzalez", 4))
reservaciones.append(("Ana Martinez", 2))
reservaciones.append(("Carlos Lopez", 6))
reservaciones.append(("Laura Sanchez", 3))
reservaciones.append(("Pedro Ramirez", 5))

print("Reservaciones iniciales agregadas al sistema.")
print()

# Mostrar todas las reservaciones
print("-" * 60)
print("LISTA DE RESERVACIONES ACTUAL:")
print("-" * 60)

for reservacion in reservaciones:
    nombre, personas = reservacion
    print(f"Reservacion: {nombre}, Para: {personas} personas.")

print()

# 3. Eliminar una reservación existente
print("-" * 60)
print("ELIMINANDO UNA RESERVACION...")
print("-" * 60)

# Vamos a eliminar la reservación de "Carlos Lopez"
reservacion_a_eliminar = ("Carlos Lopez", 6)

if reservacion_a_eliminar in reservaciones:
    reservaciones.remove(reservacion_a_eliminar)
    print(f"Reservacion de {reservacion_a_eliminar[0]} eliminada correctamente.")
else:
    print("La reservacion no existe en el sistema.")

print()

# 4. Recorrer e imprimir todas las reservaciones actuales
print("-" * 60)
print("RESERVACIONES ACTUALES:")
print("-" * 60)

for reservacion in reservaciones:
    nombre, personas = reservacion
    print(f"Reservacion: {nombre}, Para: {personas} personas.")

print()
print(f"Total de reservaciones: {len(reservaciones)}")
print()

# ========================================
# DESAFIO ADICIONAL - VERSION MEJORADA
# ========================================

print("=" * 60)
print("VERSION MEJORADA - GESTION COMPLETA DE RESERVACIONES")
print("=" * 60)
print()

# Reiniciar la lista con más reservaciones
reservaciones = [
    ("Mario Gonzalez", 4),
    ("Ana Martinez", 2),
    ("Carlos Lopez", 6),
    ("Laura Sanchez", 3),
    ("Pedro Ramirez", 5),
    ("Sofia Torres", 8)
]

def mostrar_reservaciones(lista_reservaciones):
    """Muestra todas las reservaciones de forma ordenada"""
    if not lista_reservaciones:
        print("No hay reservaciones en el sistema.")
        return
    
    print("-" * 60)
    print(f"{'No.':<5} {'Cliente':<25} {'Personas':<10}")
    print("-" * 60)
    
    for i, (nombre, personas) in enumerate(lista_reservaciones, 1):
        print(f"{i:<5} {nombre:<25} {personas:<10}")
    
    print("-" * 60)
    print(f"Total de reservaciones: {len(lista_reservaciones)}")
    print()

def buscar_reservacion(lista_reservaciones, nombre_cliente):
    """Busca una reservación por nombre del cliente"""
    for i, (nombre, personas) in enumerate(lista_reservaciones):
        if nombre.lower() == nombre_cliente.lower():
            return i  # Retorna el índice
    return -1  # No encontrado

def eliminar_reservacion(lista_reservaciones, nombre_cliente):
    """Elimina una reservación de forma segura"""
    indice = buscar_reservacion(lista_reservaciones, nombre_cliente)
    
    if indice != -1:
        reservacion_eliminada = lista_reservaciones.pop(indice)
        print(f"Reservacion de {reservacion_eliminada[0]} eliminada correctamente.")
        return True
    else:
        print(f"No se encontro ninguna reservacion a nombre de '{nombre_cliente}'.")
        return False

def agregar_reservacion(lista_reservaciones, nombre, personas):
    """Agrega una nueva reservación con validación"""
    # Verificar si ya existe una reservación con ese nombre
    if buscar_reservacion(lista_reservaciones, nombre) != -1:
        print(f"Ya existe una reservacion a nombre de '{nombre}'.")
        return False
    
    # Validar número de personas
    if personas <= 0:
        print("El numero de personas debe ser mayor a cero.")
        return False
    
    lista_reservaciones.append((nombre, personas))
    print(f"Reservacion para {nombre} ({personas} personas) agregada correctamente.")
    return True

def actualizar_reservacion(lista_reservaciones, nombre_cliente, nueva_cantidad):
    """Actualiza el número de personas de una reservación existente"""
    indice = buscar_reservacion(lista_reservaciones, nombre_cliente)
    
    if indice != -1:
        nombre_actual = lista_reservaciones[indice][0]
        # Como las tuplas son inmutables, tenemos que crear una nueva
        lista_reservaciones[indice] = (nombre_actual, nueva_cantidad)
        print(f"Reservacion de {nombre_actual} actualizada a {nueva_cantidad} personas.")
        return True
    else:
        print(f"No se encontro ninguna reservacion a nombre de '{nombre_cliente}'.")
        return False

# Demostración de las funciones mejoradas

print("1. MOSTRAR RESERVACIONES INICIALES")
mostrar_reservaciones(reservaciones)

print("2. AGREGAR NUEVA RESERVACION")
agregar_reservacion(reservaciones, "Roberto Diaz", 3)
print()

print("3. INTENTAR AGREGAR RESERVACION DUPLICADA")
agregar_reservacion(reservaciones, "Mario Gonzalez", 2)
print()

print("4. ACTUALIZAR RESERVACION EXISTENTE")
actualizar_reservacion(reservaciones, "Ana Martinez", 4)
print()

print("5. ELIMINAR RESERVACION EXISTENTE")
eliminar_reservacion(reservaciones, "Carlos Lopez")
print()

print("6. INTENTAR ELIMINAR RESERVACION QUE NO EXISTE")
eliminar_reservacion(reservaciones, "Juan Perez")
print()

print("7. LISTA FINAL DE RESERVACIONES")
mostrar_reservaciones(reservaciones)

# Estadísticas adicionales
print("=" * 60)
print("ESTADISTICAS DEL RESTAURANTE")
print("=" * 60)

total_personas = sum(personas for nombre, personas in reservaciones)
promedio_personas = total_personas / len(reservaciones) if reservaciones else 0

print(f"Total de personas esperadas: {total_personas}")
print(f"Promedio de personas por reservacion: {promedio_personas:.1f}")

# Encontrar la reservación más grande
if reservaciones:
    reservacion_grande = max(reservaciones, key=lambda x: x[1])
    print(f"Reservacion mas grande: {reservacion_grande[0]} con {reservacion_grande[1]} personas")

print()
print("=" * 60)