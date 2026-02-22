# -*- coding: utf-8 -*-
# main.py

from modelos.producto import Producto
from servicios.inventario import Inventario


def menu():
    print("""
====== SISTEMA DE INVENTARIO ======
1. Anadir producto
2. Eliminar producto
3. Actualizar producto
4. Buscar producto
5. Listar inventario
6. Salir
""")


def main():
    inventario = Inventario()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        # 1️⃣ Añadir
        if opcion == "1":
            id = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id, nombre, cantidad, precio)
            inventario.agregar_producto(producto)

        # 2️⃣ Eliminar
        elif opcion == "2":
            id = input("ID a eliminar: ")
            inventario.eliminar_producto(id)

        # 3️⃣ Actualizar
        elif opcion == "3":
            id = input("ID a actualizar: ")
            cantidad = input("Nueva cantidad (enter para omitir): ")
            precio = input("Nuevo precio (enter para omitir): ")

            cantidad = int(cantidad) if cantidad else None
            precio = float(precio) if precio else None

            inventario.actualizar_producto(id, cantidad, precio)

        # 4️⃣ Buscar
        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            resultados = inventario.buscar_por_nombre(nombre)

            if resultados:
                for p in resultados:
                    print(p.mostrar_info())
            else:
                print("❌ No se encontraron productos.")

        # 5️⃣ Listar
        elif opcion == "5":
            inventario.mostrar_inventario()

        # 6️⃣ Salir
        elif opcion == "6":
            print("Garcias, que tengas un lindo dia")
            break

        else:
            print("❌ Opción inválida.")


if __name__ == "__main__":
    main()