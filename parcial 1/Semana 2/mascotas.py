class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(
            f"Hola, soy {self.nombre}, un(a) {self.especie} "
            f"de {self.edad} año(s)."
        )

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} cumplió un año. Ahora tiene {self.edad}.")


if __name__ == "__main__":
    mascota_1 = Mascota("Luna", "gato", 2)
    mascota_2 = Mascota("Max", "perro", 4)

    mascota_1.presentarse()
    mascota_2.presentarse()

    mascota_1.cumplir_anios()
    mascota_1.presentarse()
