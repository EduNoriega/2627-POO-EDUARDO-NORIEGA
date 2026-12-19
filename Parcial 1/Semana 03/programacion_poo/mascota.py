class Mascota:
    """Representa una mascota con sus datos y comportamientos básicos."""

    def __init__(self, nombre: str, especie: str, edad: int):
        # Los atributos guardan el estado propio de cada objeto.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de esta mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de ejemplo según la especie."""
        especie = self.especie.strip().lower()
        if especie == "perro":
            sonido = "¡Guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        else:
            sonido = "emite un sonido."
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
