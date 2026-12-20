from mascota import Mascota


def registrar_mascota(numero: int) -> Mascota:
    """Solicita los datos y construye un objeto Mascota."""
    print(f"\nRegistro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ").strip()
    especie = input("Ingrese la especie: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad como un número entero.")

    return Mascota(nombre, especie, edad)


def main():
    # Se crean dos objetos independientes de la clase Mascota.
    mascotas = [registrar_mascota(1), registrar_mascota(2)]

    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
