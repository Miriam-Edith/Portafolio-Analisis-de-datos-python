# Sistema de Procesamiento de Ventas usando Funciones Lambda
# Practica de filter, map y reduce

from functools import reduce

print("=" * 70)
print("SISTEMA DE PROCESAMIENTO DE VENTAS")
print("=" * 70)
print()

# 1. Declarar lista de ventas ficticias
# Cada venta tiene un id y un monto
ventas = [
    {'id': 1, 'monto': 150},
    {'id': 2, 'monto': 200},
    {'id': 3, 'monto': 80},
    {'id': 4, 'monto': 300},
    {'id': 5, 'monto': 50},
    {'id': 6, 'monto': 175},
    {'id': 7, 'monto': 95}
]

print("VENTAS REGISTRADAS:")
print("-" * 70)
for venta in ventas:
    print(f"  Venta ID {venta['id']}: ${venta['monto']}")
print()
print(f"Total de ventas registradas: {len(ventas)}")
print()

# 2. Usar filter para obtener ventas que superan un umbral
umbral_ingresos = 100

print("=" * 70)
print(f"FILTRADO: VENTAS QUE SUPERAN ${umbral_ingresos}")
print("=" * 70)
print()

# Usar filter con lambda para filtrar ventas
ventas_filtradas = list(filter(lambda venta: venta['monto'] > umbral_ingresos, ventas))

# 3. Imprimir ventas que superan el umbral
print(f"Ventas que superan el umbral de ingresos:")
for venta in ventas_filtradas:
    print(venta)
print()
print(f"Se encontraron {len(ventas_filtradas)} ventas sobre el umbral de ${umbral_ingresos}")
print()

# 4. Usar map para aplicar impuesto del 15%
tasa_impuesto = 0.15

print("=" * 70)
print(f"TRANSFORMACION: APLICAR IMPUESTO DEL {tasa_impuesto * 100}%")
print("=" * 70)
print()

# Usar map con lambda para aplicar impuesto
# El impuesto se suma al monto original: monto + (monto * tasa)
ventas_con_impuesto = list(map(
    lambda venta: {'id': venta['id'], 'monto': venta['monto'] * (1 + tasa_impuesto)},
    ventas_filtradas
))

# 5. Imprimir ventas con impuesto aplicado
print("Ventas con impuesto aplicado:")
for venta in ventas_con_impuesto:
    print(venta)
print()

# 6. Usar reduce para calcular el ingreso total
print("=" * 70)
print("REDUCCION: CALCULAR INGRESO TOTAL")
print("=" * 70)
print()

# Usar reduce con lambda para sumar todos los montos
# El acumulador inicia en 0
ingreso_total = reduce(
    lambda acumulador, venta: acumulador + venta['monto'],
    ventas_con_impuesto,
    0
)

# 7. Imprimir ingreso total
print(f"Ingreso total de ventas: {ingreso_total:.2f}")
print()

# ========================================
# ANALISIS ADICIONAL CON MAS FUNCIONES LAMBDA
# ========================================

print("=" * 70)
print("ANALISIS ADICIONAL DE VENTAS")
print("=" * 70)
print()

# Calcular estadisticas usando lambda y funciones integradas
print("1. ESTADISTICAS BASICAS")
print("-" * 70)

# Total de todas las ventas (sin filtrar)
total_ventas = reduce(lambda acc, v: acc + v['monto'], ventas, 0)
print(f"Total de todas las ventas: ${total_ventas:.2f}")

# Venta maxima usando max con lambda
venta_maxima = max(ventas, key=lambda v: v['monto'])
print(f"Venta mas alta: ID {venta_maxima['id']} con ${venta_maxima['monto']}")

# Venta minima usando min con lambda
venta_minima = min(ventas, key=lambda v: v['monto'])
print(f"Venta mas baja: ID {venta_minima['id']} con ${venta_minima['monto']}")

# Promedio usando reduce
promedio = reduce(lambda acc, v: acc + v['monto'], ventas, 0) / len(ventas)
print(f"Venta promedio: ${promedio:.2f}")
print()

# Filtrar ventas por diferentes rangos
print("2. VENTAS POR RANGOS")
print("-" * 70)

# Ventas bajas (< 100)
ventas_bajas = list(filter(lambda v: v['monto'] < 100, ventas))
print(f"Ventas bajas (< $100): {len(ventas_bajas)} ventas")

# Ventas medias (100-200)
ventas_medias = list(filter(lambda v: 100 <= v['monto'] <= 200, ventas))
print(f"Ventas medias ($100-$200): {len(ventas_medias)} ventas")

# Ventas altas (> 200)
ventas_altas = list(filter(lambda v: v['monto'] > 200, ventas))
print(f"Ventas altas (> $200): {len(ventas_altas)} ventas")
print()

# Aplicar descuento a ventas bajas
print("3. APLICAR DESCUENTO DEL 10% A VENTAS BAJAS")
print("-" * 70)

descuento = 0.10
ventas_con_descuento = list(map(
    lambda v: {'id': v['id'], 'monto': v['monto'] * (1 - descuento)},
    ventas_bajas
))

print("Ventas bajas con descuento aplicado:")
for venta in ventas_con_descuento:
    print(f"  ID {venta['id']}: ${venta['monto']:.2f}")
print()

# Calcular comisiones
print("4. CALCULAR COMISIONES DE VENTAS")
print("-" * 70)

tasa_comision = 0.05  # 5% de comision

comisiones = list(map(
    lambda v: {'id': v['id'], 'venta': v['monto'], 'comision': v['monto'] * tasa_comision},
    ventas
))

print(f"Comisiones ({tasa_comision * 100}% de cada venta):")
for com in comisiones:
    print(f"  Venta ID {com['id']}: Monto ${com['venta']} - Comision ${com['comision']:.2f}")
print()

# Total de comisiones
total_comisiones = reduce(lambda acc, c: acc + c['comision'], comisiones, 0)
print(f"Total de comisiones a pagar: ${total_comisiones:.2f}")
print()

# Transformar ventas a formato de reporte
print("5. GENERAR REPORTE DETALLADO")
print("-" * 70)

reporte = list(map(
    lambda v: {
        'id': v['id'],
        'monto_original': v['monto'],
        'impuesto': v['monto'] * tasa_impuesto,
        'monto_con_impuesto': v['monto'] * (1 + tasa_impuesto),
        'comision': v['monto'] * tasa_comision,
        'ingreso_neto': v['monto'] * (1 + tasa_impuesto) - v['monto'] * tasa_comision
    },
    ventas
))

print("Reporte detallado de ventas:")
print(f"{'ID':<5} {'Original':<10} {'Impuesto':<10} {'+ Impuesto':<12} {'Comision':<10} {'Neto':<10}")
print("-" * 70)
for r in reporte:
    print(f"{r['id']:<5} ${r['monto_original']:<9.2f} ${r['impuesto']:<9.2f} "
          f"${r['monto_con_impuesto']:<11.2f} ${r['comision']:<9.2f} ${r['ingreso_neto']:<9.2f}")
print()

# Calcular totales del reporte
totales = reduce(
    lambda acc, r: {
        'monto_original': acc['monto_original'] + r['monto_original'],
        'impuesto': acc['impuesto'] + r['impuesto'],
        'monto_con_impuesto': acc['monto_con_impuesto'] + r['monto_con_impuesto'],
        'comision': acc['comision'] + r['comision'],
        'ingreso_neto': acc['ingreso_neto'] + r['ingreso_neto']
    },
    reporte,
    {'monto_original': 0, 'impuesto': 0, 'monto_con_impuesto': 0, 'comision': 0, 'ingreso_neto': 0}
)

print("TOTALES:")
print(f"  Monto original total: ${totales['monto_original']:.2f}")
print(f"  Impuestos totales: ${totales['impuesto']:.2f}")
print(f"  Monto con impuestos: ${totales['monto_con_impuesto']:.2f}")
print(f"  Comisiones totales: ${totales['comision']:.2f}")
print(f"  Ingreso neto total: ${totales['ingreso_neto']:.2f}")
print()

# Ordenar ventas por monto usando sorted con lambda
print("6. VENTAS ORDENADAS POR MONTO (MAYOR A MENOR)")
print("-" * 70)

ventas_ordenadas = sorted(ventas, key=lambda v: v['monto'], reverse=True)
for venta in ventas_ordenadas:
    print(f"  ID {venta['id']}: ${venta['monto']}")
print()

print("=" * 70)
print("ANALISIS COMPLETADO")
print("=" * 70)