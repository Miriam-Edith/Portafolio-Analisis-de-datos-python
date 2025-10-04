# 🛒 SIMULADOR DE COMPRA EN TIENDA
# Tienda: TechStore - Productos de Tecnología

print("=" * 80)
print("🛒 BIENVENIDO A TECHSTORE - Tu Tienda de Tecnología Favorita")
print("=" * 80)
print()

# ========================================
# 1. 🛍️ DECLARACIÓN DE PRODUCTOS
# ========================================

# Usando asignación múltiple para cada producto
nombre1, precio1, stock1, cantidad1 = "Laptop HP", 850.00, 15, 1
nombre2, precio2, stock2, cantidad2 = "Mouse Inalámbrico", 25.50, 3, 2
nombre3, precio3, stock3, cantidad3 = "Teclado Mecánico", 120.00, 8, 1
nombre4, precio4, stock4, cantidad4 = "Monitor 24 pulgadas", 299.99, 12, 2
nombre5, precio5, stock5, cantidad5 = "USB 64GB", 15.00, 20, 5

print("📦 PRODUCTOS SELECCIONADOS:\n")
print(f"1. {nombre1} - Precio: ${precio1} - Stock: {stock1} - Cantidad a comprar: {cantidad1}")
print(f"2. {nombre2} - Precio: ${precio2} - Stock: {stock2} - Cantidad a comprar: {cantidad2}")
print(f"3. {nombre3} - Precio: ${precio3} - Stock: {stock3} - Cantidad a comprar: {cantidad3}")
print(f"4. {nombre4} - Precio: ${precio4} - Stock: {stock4} - Cantidad a comprar: {cantidad4}")
print(f"5. {nombre5} - Precio: ${precio5} - Stock: {stock5} - Cantidad a comprar: {cantidad5}")
print()

# ========================================
# 3. 🧮 COMPROBACIONES Y VALIDACIONES
# ========================================

print("=" * 80)
print("🔍 VALIDACIONES Y COMPROBACIONES")
print("=" * 80)
print()

# Condición 1: Comparar si el stock de un producto es mayor que el de otro
print("1️⃣ COMPARACIÓN DE STOCKS:")
comparacion_stock = stock1 > stock2
print(f"   ¿El stock de '{nombre1}' ({stock1}) es mayor que el de '{nombre2}' ({stock2})?")
print(f"   Resultado: {comparacion_stock} ✅" if comparacion_stock else f"   Resultado: {comparacion_stock} ❌")
print()

# Condición 2: Verificar si un producto específico tiene precio mayor a 20 Y stock menor a 5
print("2️⃣ VERIFICACIÓN DE PRECIO Y STOCK:")
condicion_precio_stock = precio2 > 20 and stock2 < 5
print(f"   ¿'{nombre2}' tiene precio mayor a $20 Y stock menor a 5?")
print(f"   Precio: ${precio2} (>$20: {precio2 > 20}) | Stock: {stock2} (<5: {stock2 < 5})")
print(f"   Resultado: {condicion_precio_stock} ✅" if condicion_precio_stock else f"   Resultado: {condicion_precio_stock} ❌")
print()

# Condición 3: Comprobar si dos productos tienen el mismo nombre
print("3️⃣ COMPARACIÓN DE NOMBRES:")
mismo_nombre = nombre1 == nombre3
print(f"   ¿'{nombre1}' y '{nombre3}' tienen el mismo nombre?")
print(f"   Resultado: {mismo_nombre} ✅" if mismo_nombre else f"   Resultado: {mismo_nombre} ❌")
print()

# Condición 4: Evaluar si el precio de un producto multiplicado por su cantidad es mayor que 100
print("4️⃣ EVALUACIÓN DE SUBTOTAL:")
subtotal_producto4 = precio4 * cantidad4
es_mayor_100 = subtotal_producto4 > 100
print(f"   ¿El subtotal de '{nombre4}' es mayor a $100?")
print(f"   Cálculo: ${precio4} × {cantidad4} = ${subtotal_producto4}")
print(f"   Resultado: {es_mayor_100} ✅" if es_mayor_100 else f"   Resultado: {es_mayor_100} ❌")
print()

# Condición 5: Comparar si la cantidad de un producto es mayor a 10
print("5️⃣ VERIFICACIÓN DE CANTIDAD:")
cantidad_mayor_10 = cantidad5 > 10
print(f"   ¿La cantidad a comprar de '{nombre5}' ({cantidad5}) es mayor a 10?")
print(f"   Resultado: {cantidad_mayor_10} ✅" if cantidad_mayor_10 else f"   Resultado: {cantidad_mayor_10} ❌")
print()

# Condición 6: Aplicar un descuento del 15% usando operadores de asignación
print("6️⃣ APLICACIÓN DE DESCUENTO:")
precio_original_producto3 = precio3
print(f"   Aplicando descuento del 15% a '{nombre3}'")
print(f"   Precio original: ${precio3}")

# Aplicando descuento con operadores de asignación
precio3 *= 0.85  # Equivalente a: precio3 = precio3 * 0.85
descuento_aplicado = precio_original_producto3 - precio3

print(f"   Precio con descuento: ${precio3:.2f}")
print(f"   Ahorro: ${descuento_aplicado:.2f} 🎉")
print()

# ========================================
# 5. 💰 CÁLCULO DEL TOTAL A PAGAR
# ========================================

print("=" * 80)
print("💵 RESUMEN DE COMPRA")
print("=" * 80)
print()

# Calcular subtotales
subtotal1 = precio1 * cantidad1
subtotal2 = precio2 * cantidad2
subtotal3 = precio3 * cantidad3  # Ya tiene descuento aplicado
subtotal4 = precio4 * cantidad4
subtotal5 = precio5 * cantidad5

# Mostrar desglose
print("📋 DESGLOSE DE PRODUCTOS:\n")
print(f"   {nombre1:<25} {cantidad1} × ${precio1:<8.2f} = ${subtotal1:.2f}")
print(f"   {nombre2:<25} {cantidad2} × ${precio2:<8.2f} = ${subtotal2:.2f}")
print(f"   {nombre3:<25} {cantidad3} × ${precio3:<8.2f} = ${subtotal3:.2f} 🏷️ (15% desc.)")
print(f"   {nombre4:<25} {cantidad4} × ${precio4:<8.2f} = ${subtotal4:.2f}")
print(f"   {nombre5:<25} {cantidad5} × ${precio5:<8.2f} = ${subtotal5:.2f}")
print()

# Calcular total
total_a_pagar = subtotal1 + subtotal2 + subtotal3 + subtotal4 + subtotal5

# ========================================
# 6. 📊 IMPRIMIR TOTAL FINAL
# ========================================

print("-" * 80)
print()
print(f"🛍️ Total a pagar por los productos es: ${total_a_pagar:.2f}")
print()
print("=" * 80)

# ========================================
# 📊 INFORMACIÓN ADICIONAL
# ========================================

print()
print("📊 ESTADÍSTICAS DE LA COMPRA:")
print()

total_productos = cantidad1 + cantidad2 + cantidad3 + cantidad4 + cantidad5
precio_promedio = total_a_pagar / total_productos
producto_mas_caro = max(subtotal1, subtotal2, subtotal3, subtotal4, subtotal5)

print(f"   📦 Total de productos: {total_productos} unidades")
print(f"   💵 Precio promedio por producto: ${precio_promedio:.2f}")
print(f"   🔝 Subtotal más alto: ${producto_mas_caro:.2f}")
print(f"   💰 Descuento total aplicado: ${descuento_aplicado:.2f}")
print()

# Validación de stock suficiente
print("✅ VERIFICACIÓN DE STOCK:")
print()

stock_suficiente1 = stock1 >= cantidad1
stock_suficiente2 = stock2 >= cantidad2
stock_suficiente3 = stock3 >= cantidad3
stock_suficiente4 = stock4 >= cantidad4
stock_suficiente5 = stock5 >= cantidad5

todos_disponibles = stock_suficiente1 and stock_suficiente2 and stock_suficiente3 and stock_suficiente4 and stock_suficiente5

print(f"   {nombre1}: {'✅ Disponible' if stock_suficiente1 else '❌ Stock insuficiente'}")
print(f"   {nombre2}: {'✅ Disponible' if stock_suficiente2 else '❌ Stock insuficiente'}")
print(f"   {nombre3}: {'✅ Disponible' if stock_suficiente3 else '❌ Stock insuficiente'}")
print(f"   {nombre4}: {'✅ Disponible' if stock_suficiente4 else '❌ Stock insuficiente'}")
print(f"   {nombre5}: {'✅ Disponible' if stock_suficiente5 else '❌ Stock insuficiente'}")
print()

if todos_disponibles:
    print("🎉 ¡EXCELENTE! Todos los productos están disponibles. Compra confirmada.")
else:
    print("⚠️ ADVERTENCIA: Algunos productos no tienen stock suficiente.")

print()
print("=" * 80)
print("✨ ¡Gracias por tu compra en TechStore! ✨")
print("=" * 80)