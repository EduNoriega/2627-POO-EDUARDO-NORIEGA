def registrar_mascota():
    print("--- Registrar Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
