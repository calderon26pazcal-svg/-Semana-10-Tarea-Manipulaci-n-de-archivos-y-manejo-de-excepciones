# servicios/inventario.py

from modelos.producto import Producto

ARCHIVO_INVENTARIO = "inventario.txt"


class Inventario:
    def __init__(self):
        self.productos = []
        self._cargar_desde_archivo()

    def _cargar_desde_archivo(self):
        """Carga los productos desde inventario.txt al iniciar el programa."""
        try:
            with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    partes = linea.split("|")
                    if len(partes) != 4:
                        continue
                    id_, nombre, cantidad, precio = partes
                    producto = Producto(id_, nombre, int(cantidad), float(precio))
                    self.productos.append(producto)
            print("Inventario cargado correctamente.")
        except FileNotFoundError:
            print("No se encontro el archivo. Se creara al agregar productos.")
        except PermissionError:
            print("Sin permiso para leer el archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar: {e}")

    def _guardar_en_archivo(self):
        """Sobreescribe inventario.txt con el estado actual."""
        try:
            with open(ARCHIVO_INVENTARIO, "w", encoding="utf-8") as f:
                for p in self.productos:
                    linea = f"{p.get_id()}|{p.get_nombre()}|{p.get_cantidad()}|{p.get_precio()}\n"
                    f.write(linea)
            print("Cambios guardados en el archivo.")
        except PermissionError:
            print("Sin permiso para escribir. Los cambios NO se guardaron.")
        except Exception as e:
            print(f"Error inesperado al guardar: {e}")

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: El ID ya existe.")
                return
        self.productos.append(producto)
        print("Producto agregado correctamente.")
        self._guardar_en_archivo()

    def eliminar_producto(self, id):
        for p in self.productos:
            if p.get_id() == id:
                self.productos.remove(p)
                print("Producto eliminado.")
                self._guardar_en_archivo()
                return
        print("Producto no encontrado.")

    def actualizar_producto(self, id, cantidad=None, precio=None):
        for p in self.productos:
            if p.get_id() == id:
                if cantidad is not None:
                    p.set_cantidad(cantidad)
                if precio is not None:
                    p.set_precio(precio)
                print("Producto actualizado.")
                self._guardar_en_archivo()
                return
        print("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacio.")
            return
        print("\n--- LISTA DE PRODUCTOS ---")
        for p in self.productos:
            print(p.mostrar_info())