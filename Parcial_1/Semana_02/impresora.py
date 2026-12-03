
# Programación Orientada a Objetos
# Semana 2: Técnicas de programación
# Estudiante: Jennifer Karolina Mendoza Mendoza

class Impresora:
    # Constructor de la clase
    def __init__(self, marca, modelo, hojas_disponibles):
        self.marca = marca
        self.modelo = modelo
        self.hojas_disponibles = hojas_disponibles
        self.paginas_impresas = 0

    # Método para imprimir páginas
    def imprimir(self, cantidad):
        if 0 < cantidad <= self.hojas_disponibles:
            self.hojas_disponibles -= cantidad
            self.paginas_impresas += cantidad
            print(f"Se imprimieron {cantidad} páginas.")
        else:
            print("Cantidad inválida o papel insuficiente.")

    # Método para cargar papel
    def cargar_papel(self, cantidad):
        if cantidad > 0:
            self.hojas_disponibles += cantidad
            print(f"Se agregaron {cantidad} hojas.")
        else:
            print("La cantidad debe ser mayor que cero.")

    # Método para mostrar el estado de la impresora
    def mostrar_informacion(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Hojas disponibles: {self.hojas_disponibles}")
        print(f"Páginas impresas: {self.paginas_impresas}")


# Creación de dos objetos de la clase Impresora
impresora1 = Impresora("Epson", "L3250", 45)
impresora2 = Impresora("Canon", "G3110", 30)

# Uso del primer objeto
print("=== IMPRESORA 1 ===")
impresora1.mostrar_informacion()
impresora1.imprimir(12)
print("\nEstado actualizado:")
impresora1.mostrar_informacion()

# Uso del segundo objeto
print("\n=== IMPRESORA 2 ===")
impresora2.mostrar_informacion()
impresora2.cargar_papel(20)
impresora2.imprimir(18)
print("\nEstado actualizado:")
impresora2.mostrar_informacion()