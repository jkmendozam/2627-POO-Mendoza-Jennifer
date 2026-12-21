from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Se crea el restaurante y se registran sus datos.
restaurante = Restaurante("Sabores de Manabí")

productos = [
    Producto("Corviche", "Entrada", 1.50),
    Producto("Empanada de plátano", "Entrada", 1.50),
    Producto("Viche de pescado", "Sopa", 4.00),
    Producto("Caldo de gallina criolla", "Sopa", 5.00),
    Producto("Ceviche de pescado", "Plato fuerte", 6.00),
    Producto("Tonga de gallina", "Plato fuerte", 5.00),
    Producto("Seco de gallina criolla", "Plato fuerte", 5.00),
    Producto("Jugo de maracuyá", "Bebida", 1.25),
    Producto("Jugo de tamarindo", "Bebida", 1.25),
    Producto("Limonada", "Bebida", 1.25),
]

for producto in productos:
    restaurante.agregar_producto(producto)

clientes = [
    Cliente("Alice", 1),
    Cliente("Sebastián", 2),
    Cliente("Daniel", 3),
]

for cliente in clientes:
    restaurante.registrar_cliente(cliente)

print("Restaurante:", restaurante.nombre)
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
