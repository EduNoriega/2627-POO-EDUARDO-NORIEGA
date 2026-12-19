# 🐾 Gestión de mascotas: Programación Tradicional y POO

🎓 **Universidad:** Universidad Estatal Amazónica (UEA)  
💻 **Carrera:** Tecnología de la Información  
📚 **Semestre:** Segundo Semestre  
🅵 **Paralelo:** F  
📘 **Materia:** Programación Orientada a Objetos  
🔢 **Código:** UEA-L-UFB-030-F  
👨‍🏫 **Docente:** Ing. Edwin Gustavo Fernández Sánchez.  
🧑‍🎓 **Estudiante:** Eduardo Luis Noriega Peñafiel

## 🎯 Objetivo de la actividad

Comparar de manera práctica la programación tradicional y la programación
orientada a objetos en Python, desarrollando dos programas que resuelvan el
mismo problema: registrar y mostrar los datos básicos de una mascota. La
actividad permite reconocer cómo se organizan los datos y las operaciones en
cada enfoque, así como aplicar funciones, clases, objetos, atributos, métodos y
abstracción.

## 📝 Descripción

Este proyecto gestiona el nombre, la especie y la edad de las mascotas con dos
enfoques:

- 🧩 **Programación tradicional:** `programacion_tradicional/tradicional.py`
  utiliza variables y funciones para solicitar y mostrar la información, sin
  definir clases.
- 🐶 **Programación orientada a objetos:** `programacion_poo/main.py` registra
  dos objetos de la clase `Mascota`, definida en `programacion_poo/mascota.py`.
  La clase reúne los atributos `nombre`, `especie` y `edad`, y los métodos
  `mostrar_informacion()` y `hacer_sonido()`.

En ambos programas, los datos se solicitan por teclado y la edad debe ser un
número entero no negativo.

## ✅ Requisitos desarrollados

- ⌨️ Registro de nombre, especie y edad mediante teclado.
- 📋 Presentación organizada de la información registrada.
- 🚫 Programa tradicional elaborado con funciones y variables, sin clases.
- 🏗️ Clase `Mascota` con atributos y métodos para mostrar información y hacer
  un sonido.
- 👥 Creación y uso de al menos dos objetos `Mascota`.
- 💡 Uso de abstracción al reunir los datos y comportamientos de cada mascota
  en una clase.

## ▶️ Ejecución

Desde la carpeta raíz del proyecto:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## 💭 Reflexión

En la programación tradicional, los datos se reciben en variables y las
funciones realizan las operaciones sobre ellos. Es un enfoque directo y
adecuado para un ejercicio pequeño, aunque al crecer el programa puede resultar
más difícil mantener relacionados los datos y las operaciones.

En la programación orientada a objetos, la clase `Mascota` agrupa los datos
(atributos) y las acciones (métodos) que corresponden a cada mascota. Cada
objeto conserva su propia información, lo que facilita representar varias
mascotas y extender el sistema. Para este ejemplo pequeño ambos enfoques son
válidos; la POO aporta una estructura más organizada cuando aumenta la
complejidad.
