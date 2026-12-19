"""Módulo que define la clase Producto del restaurante."""


class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    # Constructor: inicializa los atributos propios de cada producto
    def __init__(self, nombre, categoria, precio, disponible=True):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # Método para actualizar si el producto está disponible o agotado
    def cambiar_disponibilidad(self, disponible):
        self.disponible = disponible

    # Método que devuelve la información detallada del producto
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"Producto: {self.nombre} | Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | Estado: {estado}"
        )

    # Método especial __str__(): define cómo se muestra el objeto con print()
    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"
