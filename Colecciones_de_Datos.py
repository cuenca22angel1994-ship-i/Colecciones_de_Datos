def registrar_productos():
    """
    Sistema de registro de productos para una tienda.
    Permite crear, agregar, mostrar y buscar productos.
    """
    productos = {}

    print("--- Sistema de Registro de Productos ---")

    while True:
        print("\n¿Qué deseas hacer?:")
        print("1. Agregar un nuevo producto")
        print("2. Ver todos los productos")
        print("3. Buscar un producto")
        print("4. Eliminar un producto")
        print("5. Cerrar el programa")

        opcion = input("Elige el número de la obción que quieras usar: ")

        if opcion == '1':
            nombre = input("Escriba el nombre del producto: ").strip().capitalize()
            if nombre in productos:
                print(f"¡Error! El producto '{nombre}' ya está registrdo.")
                continue
            try:
                precio = float(input(f"Escriba el precio de {nombre}: "))
                cantidad = int(input(f"Escriba la cantidad de {nombre}: "))
                if precio <= 0 or cantidad <= 0:
                    print("El precio y la cantidad deben ser valores positivos.")
                    continue
                productos[nombre] = {"precio": precio, "cantidad": cantidad}
                print(f"Producto '{nombre}' agregado exitosamente.")
            except ValueError:
                print("Entrada inválida. Asegúrate de ingresar números para el precio y la cantidad.")

        elif opcion == '2':
            if not productos:
                print("No hay productos registrados aún.")
            else:
                print("\n--- Listado de Productos ---")
                for nombre, info in productos.items():
                    print(f"Nombre: {nombre}, Precio: ${info['precio']:.2f}, Cantidad: {info['cantidad']}")

        elif opcion == '3':
            if not productos:
                print("No hay productos para buscar.")
                continue
            nombre_buscar = input("Escriba el nombre del producto a buscar: ").strip().capitalize()
            if nombre_buscar in productos:
                info = productos[nombre_buscar]
                print(f"\nProducto encontrado:")
                print(f"Nombre: {nombre_buscar}, Precio: ${info['precio']:.2f}, Cantidad: {info['cantidad']}")
            else:
                print(f"El producto '{nombre_buscar}' no se encontró.")

        elif opcion == '4':
            if not productos:
                print("No hay productos para eliminar.")
                continue
            nombre_eliminar = input("Escriba el nombre del producto a eliminar: ").strip().capitalize()
            if nombre_eliminar in productos:
                del productos[nombre_eliminar]
                print(f"El producto '{nombre_eliminar}' ha sido eliminado.")
            else:
                print(f"El producto '{nombre_eliminar}' no existe.")

        elif opcion == '5':
            print("Gracias por usar el sistema de registro. ¡Hasta luego!")
            break

        else:
            print("Opción incorrecta. Por favor, elige un número del 1 al 5.")

# Ejecutar el programa
registrar_productos()




