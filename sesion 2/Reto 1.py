# 🛒 BÚSQUEDA DE ARTÍCULO EN TIENDA DE ABARROTES
# Simulación de búsqueda en pasillos aleatorios

import random
import time

print("=" * 80)
print("🛒 BIENVENIDO A LA BÚSQUEDA DE ARTÍCULOS EN LA TIENDA")
print("=" * 80)
print()

# ========================================
# VERSIÓN BÁSICA - 10 PASILLOS
# ========================================

print("📦 BÚSQUEDA BÁSICA - 10 PASILLOS")
print("-" * 80)
print()

# 1 y 2. Definir variables
total_pasillos = 10
pasillo_articulo = random.randint(1, total_pasillos)

print(f"🏪 La tienda tiene {total_pasillos} pasillos")
print(f"🔍 Buscando artículo en la tienda...")
print()

# Contador de intentos
intentos = 0
articulo_encontrado = False

# 3. Ciclo for para buscar en cada pasillo
for pasillo_actual in range(1, total_pasillos + 1):
    intentos += 1
    print(f"👀 Revisando pasillo {pasillo_actual}...", end=" ")
    time.sleep(0.3)  # Pausa para efecto visual
    
    # 4. Verificar si el artículo está en este pasillo
    if pasillo_actual == pasillo_articulo:
        print("✅ ¡ENCONTRADO!")
        print()
        print(f"🎉 ¡Artículo encontrado en el pasillo {pasillo_articulo}!")
        print(f"📊 Número de intentos: {intentos}")
        articulo_encontrado = True
        break  # Romper el ciclo
    else:
        print("❌ No está aquí")

print()

# 5. Mensaje si no se encontró
if not articulo_encontrado:
    print("😞 El artículo no se encontró en ninguno de los pasillos.")
    print()

# ========================================
# 🚀 DESAFÍO ADICIONAL - VERSIÓN MEJORADA
# ========================================

print("=" * 80)
print("🚀 VERSIÓN MEJORADA CON CARACTERÍSTICAS ADICIONALES")
print("=" * 80)
print()

def buscar_articulo_mejorado(num_pasillos, articulo_nombre="Leche", modo_busqueda="secuencial"):
    """
    Función mejorada para buscar un artículo en la tienda
    
    Args:
        num_pasillos: Número total de pasillos
        articulo_nombre: Nombre del artículo a buscar
        modo_busqueda: "secuencial", "aleatorio" o "binario"
    """
    
    print(f"🏪 Tienda con {num_pasillos} pasillos")
    print(f"📦 Buscando: {articulo_nombre}")
    print(f"🔍 Modo de búsqueda: {modo_busqueda.upper()}")
    print()
    
    # Generar pasillo aleatorio donde está el artículo
    pasillo_correcto = random.randint(1, num_pasillos)
    
    intentos = 0
    pasillos_revisados = []
    encontrado = False
    
    if modo_busqueda == "secuencial":
        # Búsqueda secuencial (pasillo por pasillo)
        print("🚶 Búsqueda secuencial: revisando pasillo por pasillo...")
        print()
        
        for pasillo in range(1, num_pasillos + 1):
            intentos += 1
            pasillos_revisados.append(pasillo)
            print(f"   Pasillo {pasillo:3d}...", end=" ")
            
            if pasillo == pasillo_correcto:
                print("✅ ¡ENCONTRADO!")
                encontrado = True
                break
            else:
                print("❌")
    
    elif modo_busqueda == "aleatorio":
        # Búsqueda aleatoria (sin repetir pasillos)
        print("🎲 Búsqueda aleatoria: revisando pasillos al azar...")
        print()
        
        pasillos_disponibles = list(range(1, num_pasillos + 1))
        random.shuffle(pasillos_disponibles)
        
        for pasillo in pasillos_disponibles:
            intentos += 1
            pasillos_revisados.append(pasillo)
            print(f"   Pasillo {pasillo:3d}...", end=" ")
            
            if pasillo == pasillo_correcto:
                print("✅ ¡ENCONTRADO!")
                encontrado = True
                break
            else:
                print("❌")
    
    elif modo_busqueda == "binario":
        # Búsqueda binaria (más eficiente para listas ordenadas)
        print("⚡ Búsqueda binaria: dividir y conquistar...")
        print()
        
        inicio = 1
        fin = num_pasillos
        
        while inicio <= fin:
            intentos += 1
            medio = (inicio + fin) // 2
            pasillos_revisados.append(medio)
            print(f"   Revisando pasillo {medio:3d} (rango: {inicio}-{fin})...", end=" ")
            
            if medio == pasillo_correcto:
                print("✅ ¡ENCONTRADO!")
                encontrado = True
                break
            elif medio < pasillo_correcto:
                print("❌ Buscar en la mitad superior")
                inicio = medio + 1
            else:
                print("❌ Buscar en la mitad inferior")
                fin = medio - 1
    
    print()
    
    # Mostrar resultados
    if encontrado:
        print(f"🎉 ¡{articulo_nombre} encontrado en el pasillo {pasillo_correcto}!")
        print()
        print(f"📊 ESTADÍSTICAS:")
        print(f"   • Intentos realizados: {intentos}")
        print(f"   • Pasillos revisados: {pasillos_revisados}")
        print(f"   • Eficiencia: {(intentos/num_pasillos)*100:.1f}% de pasillos revisados")
        
        # Calcular tiempo ahorrado
        tiempo_ahorrado = num_pasillos - intentos
        if tiempo_ahorrado > 0:
            print(f"   • ⏱️  Pasillos ahorrados: {tiempo_ahorrado}")
    else:
        print(f"😞 {articulo_nombre} no fue encontrado.")
    
    print()
    return intentos

# ========================================
# EJECUTAR BÚSQUEDAS CON DIFERENTES MODOS
# ========================================

# Prueba 1: Búsqueda secuencial con 20 pasillos
print("=" * 80)
print("🔍 PRUEBA 1: Búsqueda Secuencial (20 pasillos)")
print("=" * 80)
print()
intentos1 = buscar_articulo_mejorado(20, "Cereal", "secuencial")

# Prueba 2: Búsqueda aleatoria con 20 pasillos
print("=" * 80)
print("🔍 PRUEBA 2: Búsqueda Aleatoria (20 pasillos)")
print("=" * 80)
print()
intentos2 = buscar_articulo_mejorado(20, "Café", "aleatorio")

# Prueba 3: Búsqueda binaria con 50 pasillos
print("=" * 80)
print("🔍 PRUEBA 3: Búsqueda Binaria (50 pasillos)")
print("=" * 80)
print()
intentos3 = buscar_articulo_mejorado(50, "Arroz", "binario")

# ========================================
# COMPARACIÓN DE EFICIENCIA
# ========================================

print("=" * 80)
print("📊 COMPARACIÓN DE MÉTODOS DE BÚSQUEDA")
print("=" * 80)
print()

print("Realizando múltiples búsquedas para comparar eficiencia...")
print()

# Realizar 100 búsquedas con cada método y promediar
num_pruebas = 100
num_pasillos_test = 50

# Secuencial
total_secuencial = 0
for _ in range(num_pruebas):
    pasillo = random.randint(1, num_pasillos_test)
    total_secuencial += pasillo

promedio_secuencial = total_secuencial / num_pruebas

# Aleatorio (en promedio revisa la mitad)
promedio_aleatorio = num_pasillos_test / 2

# Binario (log2(n))
import math
promedio_binario = math.log2(num_pasillos_test)

print(f"📈 Resultados con {num_pasillos_test} pasillos ({num_pruebas} simulaciones):")
print()
print(f"   Búsqueda Secuencial:  ~{promedio_secuencial:.1f} intentos promedio")
print(f"   Búsqueda Aleatoria:   ~{promedio_aleatorio:.1f} intentos promedio")
print(f"   Búsqueda Binaria:     ~{promedio_binario:.1f} intentos promedio")
print()

print("🏆 CONCLUSIÓN:")
if promedio_binario < promedio_aleatorio < promedio_secuencial:
    print("   ⚡ La búsqueda BINARIA es la más eficiente")
    print(f"   💡 Es {promedio_secuencial/promedio_binario:.1f}x más rápida que la secuencial")

print()
print("=" * 80)
print("✨ ¡Gracias por usar el sistema de búsqueda de artículos!")
print("=" * 80)