"""Punto de entrada principal del sistema de gestión de restaurante."""

# Importación de clases desde los módulos correspondientes
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el objeto principal del servicio (Restaurante)
    restaurante = Restaurante("Sabor Amazónico", "Av. 10 de Agosto y Pastaza, Puyo")

    # 2. Crear objetos Producto (platos y bebidas)
    producto1 = Producto("Encebollado", "Plato fuerte", 4.50)
    producto2 = Producto("Seco de pollo", "Plato fuerte", 5.00)
    producto3 = Producto("Maito de tilapia", "Plato típico", 7.50)
    producto4 = Producto("Jugo de naranja", "Bebida", 1.75)

    # Cambiar disponibilidad de un producto para probar el manejo de estado
    producto3.cambiar_disponibilidad(False)

    # 3. Agregar los productos al servicio del restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)

    # 4. Crear objetos Cliente y registrarlos en el restaurante
    cliente1 = Cliente("María Torres", "0991234567", 3)
    cliente2 = Cliente("Carlos Mendoza", "0987654321", 5)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 5. Relacionar objetos: los clientes agregan productos a su pedido
    print("=== Registro de pedidos ===")
    print(cliente1.agregar_pedido(producto1))
    print(cliente1.agregar_pedido(producto4))
    print(cliente2.agregar_pedido(producto2))
    print(cliente2.agregar_pedido(producto3))  # Producto agotado
    print()

    # 6. Mostrar la información general del restaurante (usa __str__())
    print("=== Resumen del restaurante ===")
    print(restaurante)
    print()

    # 7. Mostrar menú y clientes registrados de forma organizada
    restaurante.mostrar_menu()
    print()
    restaurante.mostrar_clientes()
    print()

    # 8. Mostrar el detalle de los pedidos de cada cliente
    print("=== Detalle de pedidos ===")
    cliente1.mostrar_pedido()
    print()
    cliente2.mostrar_pedido()
    print()

    # 9. Buscar un producto específico en el menú
    print("=== Consulta puntual de producto ===")
    encontrado = restaurante.buscar_producto("Encebollado")
    if encontrado is not None:
        print(encontrado.mostrar_informacion())
    else:
        print("Producto no encontrado.")


# Verifica que este archivo sea el punto de arranque del programa
if __name__ == "__main__":
    main()
