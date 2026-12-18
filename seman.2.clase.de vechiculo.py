class Vehiculo:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def mostrar_informacion(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")

    def encender(self):
        print(f"El vehículo {self.marca} {self.modelo} está encendido.")

# Utilización del primer objeto
vehiculo1 = Vehiculo("Toyota", "Hilux", "Blanco")
print("--- VEHÍCULO 1 ---")
vehiculo1.mostrar_informacion()
vehiculo1.encender()

# Utilización del segundo objeto
vehiculo2 = Vehiculo("Chevrolet", "D-Max", "Gris")
print("--- VEHÍCULO 2 ---")
vehiculo2.mostrar_informacion()
vehiculo2.encender()


