# Solicita los datos de una mascota y los devuelve.
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Organiza y muestra la informacion registrada.
def mostrar_informacion(nombre, especie, edad):
    print("\nDatos de la mascota")
    print("-" * 25)
    print("Nombre:", nombre)
    print("Especie:", especie)
    unidad = "año" if edad == 1 else "años"
    print("Edad:", edad, unidad)


# Variables principales del programa.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)