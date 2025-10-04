# 🚗 SISTEMA DE FINANCIAMIENTO DE AUTOMÓVILES
# Cotiza tu auto y conoce tu plan de pago

print("=" * 80)
print("🚗 BIENVENIDO AL SISTEMA DE FINANCIAMIENTO DE AUTOMÓVILES")
print("=" * 80)
print()

# ========================================
# 1. 🚗 SOLICITAR MODELO DEL AUTOMÓVIL
# ========================================

modelo_auto = input("🚗 Ingresa el modelo del automóvil que deseas comprar: ")

# ========================================
# 2. 💰 INGRESAR DATOS DEL FINANCIAMIENTO
# ========================================

# Validación para asegurar que se ingresen números válidos
while True:
    try:
        precio_auto = float(input("💰 Ingresa el precio del automóvil: $"))
        if precio_auto <= 0:
            print("⚠️ El precio debe ser mayor a cero. Intenta nuevamente.")
            continue
        break
    except ValueError:
        print("⚠️ Por favor, ingresa un número válido.")

while True:
    try:
        meses_financiamiento = int(input("📅 Ingresa el número de meses para el financiamiento: "))
        if meses_financiamiento <= 0:
            print("⚠️ El número de meses debe ser mayor a cero. Intenta nuevamente.")
            continue
        break
    except ValueError:
        print("⚠️ Por favor, ingresa un número entero válido.")

print()

# ========================================
# 3. 🧮 CÁLCULO DE LA CUOTA MENSUAL
# ========================================

# Usando operador de asignación para calcular la cuota mensual
cuota_mensual = precio_auto / meses_financiamiento

# ========================================
# 4. 🖨️ MOSTRAR DETALLES DEL FINANCIAMIENTO
# ========================================

print("=" * 80)
print("📋 DETALLES DEL FINANCIAMIENTO")
print("=" * 80)
print()

# Interpolación de strings usando f-strings
print(f"🚗 Modelo: {modelo_auto}")
print(f"💰 Precio total: ${precio_auto:,.2f}")
print(f"📅 Meses de financiamiento: {meses_financiamiento}")
print(f"💳 Cuota mensual: ${cuota_mensual:,.2f}")
print()

# ========================================
# 5. 📊 TABLA DE AMORTIZACIÓN (2 MESES)
# ========================================

print("📊 Tabla de amortización (Primeros 2 meses)")
print("-" * 80)

# Calcular pagos y saldos para los primeros 2 meses
saldo_pendiente = precio_auto

# Mes 1
saldo_pendiente -= cuota_mensual
print(f"Mes 1: Pago ${cuota_mensual:,.2f}, Saldo pendiente ${saldo_pendiente:,.2f}")

# Mes 2
saldo_pendiente -= cuota_mensual
print(f"Mes 2: Pago ${cuota_mensual:,.2f}, Saldo pendiente ${saldo_pendiente:,.2f}")

print()

# ========================================
# 🚀 DESAFÍO ADICIONAL: TABLA COMPLETA
# ========================================

# Preguntar si desea ver la tabla completa
print("=" * 80)
respuesta = input("¿Deseas ver la tabla de amortización completa? (s/n): ").lower()
print()

if respuesta == 's' or respuesta == 'si' or respuesta == 'sí':
    print("=" * 80)
    print("📊 TABLA DE AMORTIZACIÓN COMPLETA")
    print("=" * 80)
    print()
    print(f"{'Mes':<6} {'Pago Mensual':>15} {'Saldo Pendiente':>20}")
    print("-" * 80)
    
    # Reiniciar el saldo para el cálculo completo
    saldo_actual = precio_auto
    
    for mes in range(1, meses_financiamiento + 1):
        # Restar la cuota mensual del saldo
        saldo_actual -= cuota_mensual
        
        # Ajustar el último pago para evitar saldos negativos por redondeo
        if mes == meses_financiamiento:
            saldo_actual = 0.00
        
        # Imprimir la fila de la tabla
        print(f"{mes:<6} ${cuota_mensual:>14,.2f} ${saldo_actual:>19,.2f}")
    
    print("-" * 80)
    print()
    
    # Estadísticas adicionales
    print("📈 RESUMEN DEL FINANCIAMIENTO:")
    print()
    total_pagado = cuota_mensual * meses_financiamiento
    print(f"   💵 Total a pagar: ${total_pagado:,.2f}")
    print(f"   📊 Precio original: ${precio_auto:,.2f}")
    print(f"   💳 {meses_financiamiento} pagos de ${cuota_mensual:,.2f}")
    
    # Calcular años y meses
    años = meses_financiamiento // 12
    meses_restantes = meses_financiamiento % 12
    
    if años > 0 and meses_restantes > 0:
        tiempo_financiamiento = f"{años} año(s) y {meses_restantes} mes(es)"
    elif años > 0:
        tiempo_financiamiento = f"{años} año(s)"
    else:
        tiempo_financiamiento = f"{meses_restantes} mes(es)"
    
    print(f"   ⏱️  Tiempo de financiamiento: {tiempo_financiamiento}")
    print()

# ========================================
# 6. ✨ MENSAJE DE DESPEDIDA
# ========================================

print("=" * 80)
print("✨ ¡Gracias por utilizar nuestro sistema de financiamiento!")
print("🚗 Esperamos verte pronto manejando tu nuevo", modelo_auto)
print("=" * 80)
print()

# Información adicional
print("📌 NOTAS IMPORTANTES:")
print("   • Este cálculo es una simulación sin intereses")
print("   • Para un financiamiento real, consulta con tu institución financiera")
print("   • Los pagos reales pueden incluir tasas de interés y seguros")
print()
print("=" * 80)