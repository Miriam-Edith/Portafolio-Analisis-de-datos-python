# Sistema de Gestion de Prestamos de Biblioteca
# Usando diccionarios y conjuntos

print("=" * 70)
print("SISTEMA DE GESTION DE PRESTAMOS - BIBLIOTECA CENTRAL")
print("=" * 70)
print()

# 1. Definir diccionario con al menos 5 libros disponibles
# Clave alfanumerica: diccionario con titulo, autor, año
libros = {
    "L001": {
        "titulo": "The Great Gatsby",
        "autor": "F. Scott Fitzgerald",
        "año": 1925
    },
    "L002": {
        "titulo": "1984",
        "autor": "George Orwell",
        "año": 1949
    },
    "L003": {
        "titulo": "Ready Player One",
        "autor": "Ernest Cline",
        "año": 2011
    },
    "L004": {
        "titulo": "Top Gun: Maverick",
        "autor": "Peter Craig",
        "año": 2022
    },
    "L005": {
        "titulo": "Gran Turismo",
        "autor": "Jason Hall",
        "año": 2023
    }
}

# 2. Crear conjunto vacio para libros prestados
libros_prestados = set()

print("Catalogo de libros cargado correctamente.")
print(f"Total de libros en el sistema: {len(libros)}")
print()

# Funcion para mostrar todos los libros del catalogo
def mostrar_catalogo():
    """Muestra todos los libros del catalogo con sus detalles"""
    print("-" * 70)
    print("CATALOGO COMPLETO DE LIBROS")
    print("-" * 70)
    print(f"{'Codigo':<10} {'Titulo':<30} {'Autor':<25} {'Año':<6}")
    print("-" * 70)
    
    for codigo, info in libros.items():
        print(f"{codigo:<10} {info['titulo']:<30} {info['autor']:<25} {info['año']:<6}")
    
    print("-" * 70)
    print()

# 3. Prestar un libro
def prestar_libro(codigo):
    """Presta un libro si esta disponible"""
    # Verificar si el codigo existe en el catalogo
    if codigo not in libros:
        print(f"El codigo '{codigo}' no existe en el catalogo.")
        return False
    
    # Verificar si el libro ya esta prestado
    if codigo in libros_prestados:
        print(f"El libro '{libros[codigo]['titulo']}' ya esta prestado.")
        return False
    
    # Prestar el libro
    libros_prestados.add(codigo)
    print(f"Libro '{libros[codigo]['titulo']}' prestado con exito.")
    return True

# 4. Devolver un libro
def devolver_libro(codigo):
    """Devuelve un libro si esta prestado"""
    # Verificar si el codigo existe en el catalogo
    if codigo not in libros:
        print(f"El codigo '{codigo}' no existe en el catalogo.")
        return False
    
    # Verificar si el libro esta prestado
    if codigo not in libros_prestados:
        print(f"El libro '{libros[codigo]['titulo']}' no esta prestado.")
        return False
    
    # Devolver el libro
    libros_prestados.remove(codigo)
    print(f"Libro '{libros[codigo]['titulo']}' devuelto con exito.")
    return True

# 5. Mostrar libros disponibles
def mostrar_libros_disponibles():
    """Muestra solo los libros que estan disponibles para prestamo"""
    # Los disponibles son todos menos los prestados
    disponibles = set(libros.keys()) - libros_prestados
    
    if not disponibles:
        print("No hay libros disponibles en este momento.")
        return
    
    print("Libros disponibles para prestamo:")
    for codigo in sorted(disponibles):
        print(f"- '{libros[codigo]['titulo']}' ({codigo})")
    print()

# Mostrar libros prestados
def mostrar_libros_prestados():
    """Muestra los libros que estan actualmente prestados"""
    if not libros_prestados:
        print("No hay libros prestados en este momento.")
        print()
        return
    
    print("Libros actualmente prestados:")
    for codigo in sorted(libros_prestados):
        print(f"- '{libros[codigo]['titulo']}' ({codigo})")
    print()

# ========================================
# DEMOSTRACION DEL SISTEMA BASICO
# ========================================

print("=" * 70)
print("DEMOSTRACION DEL SISTEMA")
print("=" * 70)
print()

# Mostrar catalogo inicial
mostrar_catalogo()

# Mostrar libros disponibles inicialmente
print("1. ESTADO INICIAL")
mostrar_libros_disponibles()

# Prestar algunos libros
print("2. PRESTANDO LIBROS")
print("-" * 70)
prestar_libro("L001")  # The Great Gatsby
prestar_libro("L003")  # Ready Player One
print()

# Intentar prestar un libro ya prestado
print("3. INTENTAR PRESTAR LIBRO YA PRESTADO")
print("-" * 70)
prestar_libro("L001")  # Ya esta prestado
print()

# Mostrar libros disponibles ahora
print("4. LIBROS DISPONIBLES DESPUES DE PRESTAMOS")
print("-" * 70)
mostrar_libros_disponibles()

# Mostrar libros prestados
print("5. LIBROS ACTUALMENTE PRESTADOS")
print("-" * 70)
mostrar_libros_prestados()

# Devolver un libro
print("6. DEVOLVIENDO UN LIBRO")
print("-" * 70)
devolver_libro("L001")  # The Great Gatsby
print()

# Intentar devolver un libro que no esta prestado
print("7. INTENTAR DEVOLVER LIBRO NO PRESTADO")
print("-" * 70)
devolver_libro("L002")  # No esta prestado
print()

# Estado final
print("8. ESTADO FINAL")
print("-" * 70)
mostrar_libros_disponibles()
mostrar_libros_prestados()

# ========================================
# DESAFIO ADICIONAL - FUNCIONES MEJORADAS
# ========================================

print("=" * 70)
print("DESAFIO ADICIONAL - FUNCIONES AVANZADAS")
print("=" * 70)
print()

def agregar_libro(codigo, titulo, autor, año):
    """Agrega un nuevo libro al catalogo"""
    if codigo in libros:
        print(f"El codigo '{codigo}' ya existe en el catalogo.")
        return False
    
    libros[codigo] = {
        "titulo": titulo,
        "autor": autor,
        "año": año
    }
    print(f"Libro '{titulo}' agregado al catalogo con exito.")
    return True

def actualizar_libro(codigo, **kwargs):
    """Actualiza los detalles de un libro existente"""
    if codigo not in libros:
        print(f"El codigo '{codigo}' no existe en el catalogo.")
        return False
    
    # Actualizar solo los campos proporcionados
    for campo, valor in kwargs.items():
        if campo in libros[codigo]:
            libros[codigo][campo] = valor
    
    print(f"Libro '{libros[codigo]['titulo']}' actualizado con exito.")
    return True

def eliminar_libro(codigo):
    """Elimina un libro del catalogo si no esta prestado"""
    if codigo not in libros:
        print(f"El codigo '{codigo}' no existe en el catalogo.")
        return False
    
    if codigo in libros_prestados:
        print(f"No se puede eliminar el libro '{libros[codigo]['titulo']}' porque esta prestado.")
        return False
    
    titulo = libros[codigo]['titulo']
    del libros[codigo]
    print(f"Libro '{titulo}' eliminado del catalogo.")
    return True

def buscar_libro(termino):
    """Busca libros por titulo o autor"""
    resultados = []
    termino_lower = termino.lower()
    
    for codigo, info in libros.items():
        if termino_lower in info['titulo'].lower() or termino_lower in info['autor'].lower():
            resultados.append((codigo, info))
    
    if not resultados:
        print(f"No se encontraron libros con el termino '{termino}'.")
        return
    
    print(f"Resultados de busqueda para '{termino}':")
    print("-" * 70)
    for codigo, info in resultados:
        estado = "PRESTADO" if codigo in libros_prestados else "DISPONIBLE"
        print(f"[{codigo}] {info['titulo']} - {info['autor']} ({info['año']}) - {estado}")
    print()

# Demostracion de funciones adicionales

print("1. AGREGAR NUEVO LIBRO")
print("-" * 70)
agregar_libro("L006", "Dune", "Frank Herbert", 1965)
print()

print("2. INTENTAR AGREGAR LIBRO CON CODIGO DUPLICADO")
print("-" * 70)
agregar_libro("L001", "Libro Duplicado", "Autor X", 2024)
print()

print("3. ACTUALIZAR INFORMACION DE UN LIBRO")
print("-" * 70)
actualizar_libro("L004", titulo="Top Gun: Maverick (Novelization)", año=2023)
print()

print("4. BUSCAR LIBROS POR TERMINO")
print("-" * 70)
buscar_libro("gun")
buscar_libro("orwell")
print()

print("5. INTENTAR ELIMINAR LIBRO PRESTADO")
print("-" * 70)
eliminar_libro("L003")  # Esta prestado
print()

print("6. ELIMINAR LIBRO DISPONIBLE")
print("-" * 70)
eliminar_libro("L005")
print()

print("7. CATALOGO FINAL")
mostrar_catalogo()

# Estadisticas
print("=" * 70)
print("ESTADISTICAS DE LA BIBLIOTECA")
print("=" * 70)
print(f"Total de libros en catalogo: {len(libros)}")
print(f"Libros prestados: {len(libros_prestados)}")
print(f"Libros disponibles: {len(libros) - len(libros_prestados)}")
print(f"Tasa de prestamo: {(len(libros_prestados) / len(libros) * 100):.1f}%")
print()
print("=" * 70)