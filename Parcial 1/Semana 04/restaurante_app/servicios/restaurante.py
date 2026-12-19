"""Módulo de servicio que administra los productos y clientes del restaurante."""


class Restaurante:
    """Gestiona las operaciones principales del restaurante."""

    # Constructor: inicializa la información general y las colecciones del sistema
    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []
        self.clientes = []

    # Agrega un objeto Producto al menú del restaurante
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Registra un objeto Cliente en el sistema del restaurante
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Busca un producto por su nombre sin distinguir mayúsculas o minúsculas
    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    # Muestra en consola todos los productos registrados usando __str__()
    def mostrar_menu(self):
        print(f"--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"  - {producto}")

    # Muestra en consola todos los clientes registrados usando __str__()
    def mostrar_clientes(self):
        print(f"--- Clientes registrados en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"  - {cliente}")

    # Método especial __str__(): resumen general al imprimir el restaurante
    def __str__(self):
        return (
            f"Restaurante '{self.nombre}' ({self.direccion}) | "
            f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )
