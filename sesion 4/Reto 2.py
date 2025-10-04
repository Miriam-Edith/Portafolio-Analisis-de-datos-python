# Sistema de Busqueda y Filtrado de Productos eCommerce
# Usando funciones con parametros opcionales y manejo de excepciones

print("=" * 70)
print("SISTEMA DE BUSQUEDA DE PRODUCTOS - eCOMMERCE")
print("=" * 70)
print()

# 2. Crear lista de productos
# Cada producto es un diccionario con nombre, marca y categoria
productos = [
    {
        "nombre": "Laptop Dell Inspiron",
        "marca": "Dell",
        "categoria": "Electronica"
    },
    {
        "nombre": "Mouse Logitech MX",
        "marca": "Logitech",
        "categoria": "Electronica"
    },
    {
        "nombre": "Teclado Mecanico HP",
        "marca": "HP",
        "categoria": "Electronica"
    },
    {
        "nombre": "Zapatillas Nike Air",
        "marca": "Nike",
        "categoria": "Deportes"
    },
    {
        "nombre": "Balon Adidas Champions",
        "marca": "Adidas",
        "categoria": "Deportes"
    },
    {
        "nombre": "Monitor Samsung 27",
        "marca": "Samsung",
        "categoria": "Electronica"
    },
    {
        "nombre": "Audifonos Sony WH-1000",
        "marca": "Sony",
        "categoria": "Electronica"
    },
    {
        "nombre": "Camiseta Adidas Running",
        "marca": "Adidas",
        "categoria": "Deportes"
    }
]

print(f"Catalogo cargado: {len(productos)} productos disponibles")
print()

# 1. Definir funcion buscar_productos con parametros opcionales
def buscar_productos(nombre=None, marca=None, categoria=None):
    """
    Busca productos segun criterios opcionales
    
    Args:
        nombre: Nombre del producto (opcional)
        marca: Marca del producto (opcional)
        categoria: Categoria del producto (opcional)
    
    Returns:
        Lista de productos que cumplen los criterios
    """
    resultados = []
    
    # Recorrer todos los productos
    for producto in productos:
        # Iniciar asumiendo que cumple todos los criterios
        cumple_criterios = True
        
        # Verificar nombre si fue proporcionado
        if nombre is not None:
            # Busqueda case-insensitive y parcial
            if nombre.lower() not in producto["nombre"].lower():
                cumple_criterios = False
        
        # Verificar marca si fue proporcionada
        if marca is not None:
            if marca.lower() != producto["marca"].lower():
                cumple_criterios = False
        
        # Verificar categoria si fue proporcionada
        if categoria is not None:
            if categoria.lower() != producto["categoria"].lower():
                cumple_criterios = False
        
        # Si cumple todos los criterios, agregarlo a resultados
        if cumple_criterios:
            resultados.append(producto)
    
    return resultados

def mostrar_resultados(resultados, criterios=""):
    """
    Muestra los resultados de busqueda de forma clara
    
    Args:
        resultados: Lista de productos encontrados
        criterios: Descripcion de los criterios de busqueda
    """
    print("-" * 70)
    if criterios:
        print(f"Busqueda: {criterios}")
    print("-" * 70)
    
    if len(resultados) == 0:
        print("No se encontraron productos que cumplan con los criterios.")
    else:
        print(f"Se encontraron {len(resultados)} producto(s):")
        print()
        for producto in resultados:
            print(f"Producto encontrado: {producto['nombre']} - Marca: {producto['marca']} - Categoria: {producto['categoria']}")
    
    print()

# ========================================
# 3. PROBAR LA FUNCION CON DIFERENTES COMBINACIONES
# ========================================

print("=" * 70)
print("PRUEBAS DE BUSQUEDA")
print("=" * 70)
print()

# Prueba 1: Buscar por marca
print("1. BUSCAR TODOS LOS PRODUCTOS DE LA MARCA 'Adidas'")
resultados = buscar_productos(marca="Adidas")
mostrar_resultados(resultados, "Marca: Adidas")

# Prueba 2: Buscar por categoria
print("2. BUSCAR TODOS LOS PRODUCTOS DE LA CATEGORIA 'Electronica'")
resultados = buscar_productos(categoria="Electronica")
mostrar_resultados(resultados, "Categoria: Electronica")

# Prueba 3: Buscar por marca Y categoria (ambas condiciones)
print("3. BUSCAR PRODUCTOS DE LA MARCA 'Adidas' Y CATEGORIA 'Deportes'")
resultados = buscar_productos(marca="Adidas", categoria="Deportes")
mostrar_resultados(resultados, "Marca: Adidas AND Categoria: Deportes")

# Prueba 4: Buscar por nombre parcial
print("4. BUSCAR PRODUCTOS QUE CONTENGAN 'Mouse' EN EL NOMBRE")
resultados = buscar_productos(nombre="Mouse")
mostrar_resultados(resultados, "Nombre contiene: Mouse")

# Prueba 5: Buscar combinacion que no existe
print("5. BUSCAR PRODUCTOS DE LA MARCA 'Nike' Y CATEGORIA 'Electronica'")
resultados = buscar_productos(marca="Nike", categoria="Electronica")
mostrar_resultados(resultados, "Marca: Nike AND Categoria: Electronica")

# Prueba 6: Buscar con los tres criterios
print("6. BUSCAR CON NOMBRE, MARCA Y CATEGORIA")
resultados = buscar_productos(nombre="Laptop", marca="Dell", categoria="Electronica")
mostrar_resultados(resultados, "Nombre: Laptop, Marca: Dell, Categoria: Electronica")

# ========================================
# DESAFIO ADICIONAL - VERSION CON MANEJO DE EXCEPCIONES
# ========================================

print("=" * 70)
print("DESAFIO ADICIONAL - VERSION CON MANEJO DE EXCEPCIONES")
print("=" * 70)
print()

def buscar_productos_segura(nombre=None, marca=None, categoria=None):
    """
    Version mejorada con manejo de excepciones
    
    Args:
        nombre: Nombre del producto (opcional)
        marca: Marca del producto (opcional)
        categoria: Categoria del producto (opcional)
    
    Returns:
        Lista de productos que cumplen los criterios o lista vacia en caso de error
    """
    try:
        # Validar que al menos un criterio fue proporcionado
        if nombre is None and marca is None and categoria is None:
            raise ValueError("Debe proporcionar al menos un criterio de busqueda")
        
        # Validar tipos de datos
        if nombre is not None and not isinstance(nombre, str):
            raise TypeError("El nombre debe ser una cadena de texto")
        
        if marca is not None and not isinstance(marca, str):
            raise TypeError("La marca debe ser una cadena de texto")
        
        if categoria is not None and not isinstance(categoria, str):
            raise TypeError("La categoria debe ser una cadena de texto")
        
        # Validar que la lista de productos existe y no esta vacia
        if not productos:
            raise Exception("El catalogo de productos esta vacio")
        
        resultados = []
        
        # Recorrer productos de forma segura
        for producto in productos:
            try:
                # Verificar que el producto tiene las claves necesarias
                if "nombre" not in producto or "marca" not in producto or "categoria" not in producto:
                    print(f"Advertencia: Producto con datos incompletos omitido")
                    continue
                
                cumple_criterios = True
                
                # Verificar nombre
                if nombre is not None:
                    if nombre.lower() not in producto["nombre"].lower():
                        cumple_criterios = False
                
                # Verificar marca
                if marca is not None:
                    if marca.lower() != producto["marca"].lower():
                        cumple_criterios = False
                
                # Verificar categoria
                if categoria is not None:
                    if categoria.lower() != producto["categoria"].lower():
                        cumple_criterios = False
                
                if cumple_criterios:
                    resultados.append(producto)
            
            except KeyError as e:
                print(f"Error: Clave faltante en producto: {e}")
                continue
            except Exception as e:
                print(f"Error al procesar producto: {e}")
                continue
        
        return resultados
    
    except ValueError as e:
        print(f"Error de validacion: {e}")
        return []
    except TypeError as e:
        print(f"Error de tipo de dato: {e}")
        return []
    except Exception as e:
        print(f"Error inesperado durante la busqueda: {e}")
        return []

# Pruebas con manejo de excepciones
print("1. BUSQUEDA SIN CRITERIOS (debe generar error)")
print("-" * 70)
resultados = buscar_productos_segura()
print()

print("2. BUSQUEDA CON TIPO DE DATO INCORRECTO")
print("-" * 70)
resultados = buscar_productos_segura(marca=123)  # Deberia ser string
print()

print("3. BUSQUEDA NORMAL CON MANEJO DE EXCEPCIONES")
print("-" * 70)
resultados = buscar_productos_segura(marca="Sony")
mostrar_resultados(resultados, "Marca: Sony (con manejo de excepciones)")

# Funcion interactiva opcional
def busqueda_interactiva():
    """Permite al usuario hacer busquedas interactivas"""
    print("=" * 70)
    print("BUSQUEDA INTERACTIVA")
    print("=" * 70)
    print()
    print("Ingresa los criterios de busqueda (deja en blanco para omitir)")
    print()
    
    try:
        nombre = input("Nombre del producto (opcional): ").strip()
        marca = input("Marca (opcional): ").strip()
        categoria = input("Categoria (opcional): ").strip()
        
        # Convertir strings vacios a None
        nombre = nombre if nombre else None
        marca = marca if marca else None
        categoria = categoria if categoria else None
        
        print()
        resultados = buscar_productos_segura(nombre, marca, categoria)
        
        criterios = []
        if nombre:
            criterios.append(f"Nombre: {nombre}")
        if marca:
            criterios.append(f"Marca: {marca}")
        if categoria:
            criterios.append(f"Categoria: {categoria}")
        
        mostrar_resultados(resultados, ", ".join(criterios))
    
    except KeyboardInterrupt:
        print("\nBusqueda cancelada por el usuario.")
    except Exception as e:
        print(f"Error durante la busqueda interactiva: {e}")

# Descomentar la siguiente linea para activar busqueda interactiva
# busqueda_interactiva()

# Estadisticas del catalogo
print("=" * 70)
print("ESTADISTICAS DEL CATALOGO")
print("=" * 70)

# Contar productos por categoria
categorias = {}
for producto in productos:
    cat = producto["categoria"]
    categorias[cat] = categorias.get(cat, 0) + 1

print("Productos por categoria:")
for cat, cantidad in categorias.items():
    print(f"  {cat}: {cantidad} productos")

print()

# Contar productos por marca
marcas = {}
for producto in productos:
    mar = producto["marca"]
    marcas[mar] = marcas.get(mar, 0) + 1

print("Productos por marca:")
for mar, cantidad in marcas.items():
    print(f"  {mar}: {cantidad} productos")

print()
print("=" * 70)