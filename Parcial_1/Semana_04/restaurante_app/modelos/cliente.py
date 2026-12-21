class Cliente:
    # Inicializa los datos del cliente.
    def __init__(self, nombre, mesa):
        self.nombre = nombre
        self.mesa = mesa

    # Muestra el nombre del cliente y su mesa.
    def __str__(self):
        return f"{self.nombre} | Mesa {self.mesa}"
