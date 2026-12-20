# Registro de una mascota usando programación tradicional.


def registrar_mascota():
    """Solicita los datos de una mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad como un numero entero.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma ordenada la información registrada."""
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} ano(s)")


# Programa principal: registrar y mostrar una mascota.
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)
