
class Producto:
    def __init__(self, nombre, precio, cantidad):

        if type(precio) in [int, float] and type(cantidad) is int and type(nombre) is str:
            if precio >= 0 and cantidad >= 0 and nombre:
                try:
                    self.nombre = str(nombre)
                    self.precio = float(precio)
                    self.cantidad = int(cantidad)
                except Exception as e:
                    raise ValueError(f"Error al crear el producto: {e}")
            else:
                raise ValueError("El precio y la cantidad deben ser valores no negativos.")
        else:
            raise TypeError("El precio debe ser un número (int o float) y la cantidad debe ser un entero.")
        
    def actualizar_precio(self,nuevo_precio):
        if type(nuevo_precio) in [int, float]:
            if nuevo_precio >= 0:
                self.precio = float(nuevo_precio)
            else:
                raise ValueError("El nuevo precio debe ser un valor no negativo.")
        else:
            raise TypeError("El nuevo precio debe ser un número (int o float).")

    def actualizar_cantidad(self,nueva_cantidad):
        if type(nueva_cantidad) is int:
            if nueva_cantidad >= 0:
                self.cantidad = int(nueva_cantidad)
            else:
                raise ValueError("La nueva cantidad debe ser un valor no negativo.")
        else:
            raise TypeError("La nueva cantidad debe ser un entero.")
        
    def calcular_valor_total(self):
        return self.precio * self.cantidad
    
    def __str__(self):
        return f"Producto: {self.nombre}, Precio: {self.precio}, Cantidad: {self.cantidad}"
    
class Inventario:
    def __init__(self):
        self.productos = list()

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.productos.append(producto)
        else:
            raise TypeError("Solo se pueden agregar objetos de tipo Producto al inventario.")
    
    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre == nombre:
                return producto
        return None
    
    def calcular_valor_inventario(self):
        suma = 0
        for producto in self.productos:
            suma += producto.cantidad * producto.precio
        return suma
    
    def listar_productos(self):
        for producto in self.productos:
            print(f"Producto: {producto.nombre} ; Cantidad: {producto.cantidad} ; Precio: {producto.precio}")
    

def menu_principal(inventario):

    while True:
        print("\n--- Sistema de Inventario ---")
        print("1. Agregar Producto")
        print("2. Buscar Producto")
        print("3. Calcular Valor Total del Inventario")
        print("4. Listar Productos")
        print("5. Salir")

        opcion = input("Seleccione una opción (1-5): ")

        if opcion == '1':
            nombre = input("Ingrese el nombre del producto: ")
            precio = float(input("Ingrese el precio del producto: "))
            cantidad = int(input("Ingrese la cantidad del producto: "))
            try:
                nuevo_producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(nuevo_producto)
                print("Producto agregado exitosamente.")
            except (ValueError, TypeError) as e:
                print(f"Error al agregar producto: {e}")

        elif opcion == '2':
            nombre = input("Ingrese el nombre del producto a buscar: ")
            producto = inventario.buscar_producto(nombre)
            if producto:
                print(producto)
            else:
                print("Producto no encontrado.")

        elif opcion == '3':
            valor_total = inventario.calcular_valor_inventario()
            print(f"Valor total del inventario: {valor_total}")

        elif opcion == '4':
            inventario.listar_productos()

        elif opcion == '5':
            print("Saliendo del sistema de inventario.")
            break

        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")

                
        
if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)
    