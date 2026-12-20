class Mascota:
    # Constructor que inicializa los datos de la mascota.
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Muestra los datos registrados de la mascota.
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        unidad = "año" if self.edad == 1 else "años"
        print("Edad:", self.edad, unidad)

    # Simula un sonido según la especie.
    def hacer_sonido(self):
        if self.especie.lower() == "lorita":
            print(self.nombre, "dice: ¡Pío pío!")
        elif self.especie.lower() == "hámster":
            print(self.nombre, "dice: ¡Chirrido chirrido!")
        else:
            print(self.nombre, "hace un sonido.")