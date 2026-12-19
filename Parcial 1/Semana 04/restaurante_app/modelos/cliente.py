"""Módulo que define la clase Cliente del restaurante."""


class Cliente:
    """Representa a un cliente que visita el restaurante y realiza pedidos."""

    # Constructor: inicializa los datos básicos del cliente y su lista de pedidos
    def __init__(self, nombre, telefono, mesa):
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa
        self.productos_pedidos = []

    # Método que relaciona al cliente con un objeto Producto
    def agregar_pedido(self, producto):
        if producto.disponible:
            self.productos_pedidos.append(producto)
            return f"Se agregó '{producto.nombre}' al pedido de {self.nombre}."
        return f"No se pudo agregar '{producto.nombre}' porque está agotado."

    # Método que calcula el total a pagar sumando los precios de los productos pedidos
    def calcular_total(self):
        total = 0.0
        for producto in self.productos_pedidos:
            total += producto.precio
        return total

    # Método que devuelve los datos principales del cliente
    def mostrar_informacion(self):
        return (
            f"Cliente: {self.nombre} | Teléfono: {self.telefono} | "
            f"Mesa: {self.mesa}"
        )

    # Método que imprime el detalle del pedido actual del cliente
    def mostrar_pedido(self):
        print(f"Pedido de {self.nombre} (Mesa {self.mesa}):")
        if not self.productos_pedidos:
            print("  - Sin productos registrados.")
            return

        for producto in self.productos_pedidos:
            print(f"  - {producto.nombre} (${producto.precio:.2f})")
        print(f"  Total a pagar: ${self.calcular_total():.2f}")

    # Método especial __str__(): define cómo se representa el cliente como texto
    def __str__(self):
        cantidad = len(self.productos_pedidos)
        return (
            f"{self.nombre} | Mesa {self.mesa} | Tel: {self.telefono} | "
            f"Productos pedidos: {cantidad}"
        )
