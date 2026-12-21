# Organización modular de un proyecto Python aplicando Programación Orientada a Objetos

**Estudiante:** Jennifer Karolina Mendoza Mendoza.

## Descripción

El proyecto representa un sistema básico de gestión de un restaurante llamado Sabores de Manabí. Permite registrar productos de la gastronomía manabita y clientes, organizando sus datos para mostrarlos en la consola.

## Estructura del proyecto

- `modelos/producto.py`: define la clase `Producto`, sus datos y su representación como texto.
- `modelos/cliente.py`: define la clase `Cliente`, sus datos y su representación como texto.
- `servicios/restaurante.py`: define la clase `Restaurante` y los métodos para registrar y mostrar productos y clientes.
- `main.py`: crea el restaurante, los productos y los clientes, los registra y coordina la salida en consola.

## Ejecución

Desde `Semana_04`, ejecutar:

```text
python restaurante_app/main.py
```

## Reflexión

Organizar el programa en módulos permite que el código sea más fácil de entender y modificar. En este proyecto, cada clase tiene una responsabilidad diferente y el archivo principal se encarga de coordinar su funcionamiento. De esta manera, se evita tener todo el código en un solo archivo.
