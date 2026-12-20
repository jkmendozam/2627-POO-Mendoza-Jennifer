from mascota import Mascota


# Se crean dos objetos con datos diferentes.
lorita = Mascota("Lulú", "lorita", 3)
hamster = Mascota("Canelo", "hámster", 1)

# Se muestran los datos y los sonidos de ambas mascotas.
print("Información de Lulú:")
lorita.mostrar_informacion()
lorita.hacer_sonido()

print("\nInformación de Canelo:")
hamster.mostrar_informacion()
hamster.hacer_sonido()