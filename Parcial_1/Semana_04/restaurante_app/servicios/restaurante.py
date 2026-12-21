class Restaurante:
    # Cada instancia inicia con listas propias de productos y clientes.
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agrega un producto a la lista del restaurante.
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Registra un cliente en la lista del restaurante.
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Organiza y muestra los productos registrados.
    def mostrar_productos(self):
        print("\nProductos:")
        for producto in self.productos:
            print("-", producto)

    # Organiza y muestra los clientes registrados.
    def mostrar_clientes(self):
        print("\nClientes:")
        for cliente in self.clientes:
            print("-", cliente)
