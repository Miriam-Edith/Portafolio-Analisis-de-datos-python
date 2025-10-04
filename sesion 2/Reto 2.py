# Sistema de Pedido a Domicilio
# Práctica de ciclos while y match

# 1. Inicializar la variable para acumular el total
pedido_total = 0

print("Bienvenido al sistema de pedido a domicilio.")
print()

# 2. Bucle while para mostrar el menú y procesar pedidos
while True:
    # Mostrar el menú
    print("-" * 40)
    print("MENU")
    print("-" * 40)
    print("1. Pizza - $10")
    print("2. Hamburguesa - $8")
    print("3. Ensalada - $7")
    print("4. Ver total actual")  # Desafío adicional
    print("0. Finalizar pedido")
    print("-" * 40)
    print()
    
    # 3. Solicitar opción al usuario
    opcion = input("Introduce el numero de la opcion que deseas: ")
    print()
    
    # Si el usuario quiere finalizar
    if opcion == "0":
        print("-" * 40)
        print(f"El total de su pedido es: ${pedido_total}")
        print("Gracias por su pedido. Buen provecho!")
        print("-" * 40)
        break  # Terminar el bucle
    
    # Desafío adicional: Ver total actual sin finalizar
    if opcion == "4":
        if pedido_total == 0:
            print("Aun no has agregado productos a tu pedido.")
        else:
            print(f"Total acumulado hasta ahora: ${pedido_total}")
        print()
        continue  # Volver al inicio del bucle
    
    # Usar match para determinar el precio según la opción
    match opcion:
        case "1":
            producto = "Pizza"
            precio = 10
            pedido_total += precio
            print(f"Anadiste {producto} a tu pedido. Total actual: ${pedido_total}")
        
        case "2":
            producto = "Hamburguesa"
            precio = 8
            pedido_total += precio
            print(f"Anadiste {producto} a tu pedido. Total actual: ${pedido_total}")
        
        case "3":
            producto = "Ensalada"
            precio = 7
            pedido_total += precio
            print(f"Anadiste {producto} a tu pedido. Total actual: ${pedido_total}")
        
        case _:
            # 4. Opción no válida
            print("Opcion no valida. Por favor, intenta nuevamente.")
            print()
            continue  # Volver al inicio del bucle sin preguntar si desea continuar
    
    print()
    
    # 5. Preguntar si desea continuar añadiendo productos
    continuar = input("Deseas seguir anadiendo productos? (si/no): ").lower()
    print()
    
    # Si no quiere continuar, mostrar total y terminar
    if continuar == "no" or continuar == "n":
        print("-" * 40)
        print(f"El total de su pedido es: ${pedido_total}")
        print("Gracias por su pedido. Buen provecho!")
        print("-" * 40)
        break