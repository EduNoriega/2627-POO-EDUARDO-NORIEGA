# 🍽️ Sistema de Gestión de Restaurante (POO Modular)

🎓 **Universidad:** Universidad Estatal Amazónica (UEA)  
💻 **Carrera:** Tecnología de la Información  
📚 **Semestre:** Segundo Semestre  
🅵 **Paralelo:** F  
📘 **Materia:** Programación Orientada a Objetos  
🔢 **Código:** UEA-L-UFB-030-F  
👨‍🏫 **Docente:** Ing. Edwin Gustavo Fernández Sánchez, Mgs.  
🧑‍🎓 **Estudiante:** Eduardo Luis Noriega Peñafiel

## 🎯 Objetivo de la actividad

Aplicar las características fundamentales de la Programación Orientada a Objetos (clases, objetos, constructores, atributos, métodos, método especial `__str__()`, relación entre objetos e importaciones) en un proyecto Python organizado de forma modular, separando responsabilidades entre modelos, servicios y el archivo principal de ejecución.

## 📝 Descripción del sistema

Se desarrolló un sistema básico de gestión para un restaurante (**"Sabor Amazónico"**) que permite registrar productos del menú (platos y bebidas), registrar clientes, gestionar la disponibilidad de los productos, asociar pedidos a cada cliente y consultar la información registrada de forma organizada en consola.

## 📂 Estructura del proyecto

```text
Semana 04/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada módulo

- **`modelos/__init__.py`**: Define la carpeta `modelos` como un paquete Python.
- **`modelos/producto.py`**: Contiene la clase `Producto`, encargada de representar un plato o bebida con sus atributos (`nombre`, `categoria`, `precio`, `disponible`) y métodos (`cambiar_disponibilidad()`, `mostrar_informacion()` y `__str__()`).
- **`modelos/cliente.py`**: Contiene la clase `Cliente`, encargada de representar a un comensal con sus atributos (`nombre`, `telefono`, `mesa`, `productos_pedidos`) y métodos (`agregar_pedido()`, `calcular_total()`, `mostrar_informacion()`, `mostrar_pedido()` y `__str__()`).
- **`servicios/__init__.py`**: Define la carpeta `servicios` como un paquete Python.
- **`servicios/restaurante.py`**: Contiene la clase `Restaurante`, que administra los productos y clientes del sistema mediante sus atributos (`nombre`, `direccion`, `productos`, `clientes`) y métodos (`agregar_producto()`, `registrar_cliente()`, `buscar_producto()`, `mostrar_menu()`, `mostrar_clientes()` y `__str__()`).
- **`main.py`**: Punto de arranque del programa. Importa las clases desde `modelos` y `servicios`, crea los objetos, los relaciona entre sí y muestra los resultados en consola.

## ✅ Requisitos cumplidos

- Organización modular en paquetes `modelos`, `servicios` y punto de entrada `main.py`.
- Dos clases en `modelos` (`Producto` y `Cliente`) y una clase en `servicios` (`Restaurante`).
- Uso del constructor `__init__()` en todas las clases.
- Atributos y métodos pertinentes al contexto de un restaurante.
- Implementación del método especial `__str__()` para mejorar la lectura al imprimir objetos con `print()`.
- Interacción entre objetos (`Restaurante` gestiona `Producto` y `Cliente`; `Cliente` agrega objetos `Producto` a su pedido).
- Importaciones claras entre módulos y comentarios breves explicando cada sección.

## ▶️ Ejecución

Desde la carpeta `Parcial 1/Semana 04/`:

```bash
python restaurante_app/main.py
```

O entrando directamente a `restaurante_app/`:

```bash
cd restaurante_app
python main.py
```

## 💭 Reflexión

Modularizar un proyecto y separar responsabilidades permite que cada archivo tenga una función clara y fácil de entender. En lugar de concentrar todas las clases y la lógica en un único archivo, dividir el sistema en `modelos`, `servicios` y `main.py` mejora la organización del código, facilita su mantenimiento cuando se necesiten realizar cambios o correcciones y permite reutilizar las clases en otras partes del proyecto. Además, hace posible que la aplicación escale de manera ordenada si en el futuro se agregan nuevas funcionalidades.
