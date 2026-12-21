class Producto:
    # Inicializa los datos principales de un producto.
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Muestra el producto con su precio en formato monetario.
    def __str__(self):
        return f"{self.nombre} | {self.categoria} | ${self.precio:.2f}"
