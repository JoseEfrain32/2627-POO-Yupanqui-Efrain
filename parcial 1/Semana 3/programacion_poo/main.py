# Programa principal: creación y uso de objetos Mascota.

from mascota import Mascota


# Cada objeto conserva sus propios atributos y usa los mismos métodos.
mascota_1 = Mascota("Princesa", "gato", 2)
mascota_2 = Mascota("Spanqui", "perro", 4)
mascota_3 = Mascota("Gusgus", "hamster", 3)

mascota_1.mostrar_informacion()
mascota_1.hacer_sonido()

mascota_2.mostrar_informacion()
mascota_2.hacer_sonido()

mascota_3.mostrar_informacion()
mascota_3.hacer_sonido()
