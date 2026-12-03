# Semana 2: Técnicas de programación

## Objetivo

Aplicar técnicas básicas de programación orientada a objetos mediante la creación de una clase, sus atributos y métodos, así como la instancia de objetos en Python.

## Descripción del programa

El programa `impresora.py` representa el funcionamiento de una impresora. Permite consultar sus datos, imprimir páginas, cargar papel y mostrar el estado actualizado de cada objeto creado.

## Clase `Impresora`

La clase `Impresora` define las características y acciones comunes de una impresora.

### Atributos

- `marca`: marca de la impresora.
- `modelo`: modelo de la impresora.
- `hojas_disponibles`: cantidad de hojas disponibles.
- `paginas_impresas`: número de páginas impresas.

### Métodos

- `__init__(marca, modelo, hojas_disponibles)`: inicializa los datos de la impresora.
- `imprimir(cantidad)`: imprime páginas si la cantidad es válida y existe suficiente papel.
- `cargar_papel(cantidad)`: agrega hojas disponibles a la impresora.
- `mostrar_informacion()`: presenta la marca, el modelo, las hojas disponibles y las páginas impresas.

## Objetos creados

Se crean dos objetos de la clase `Impresora`:

- **Impresora 1:** Epson L3250, con 45 hojas disponibles.
- **Impresora 2:** Canon G3110, con 30 hojas disponibles.

En la impresora Epson se imprimen 12 páginas. En la impresora Canon se cargan 20 hojas y luego se imprimen 18 páginas.

## Instrucciones de ejecución

1. Abrir una terminal en la carpeta `Parcial_1/Semana_02`.
2. Ejecutar el siguiente comando:

   ```bash
   python impresora.py
   ```

También puede ejecutarse desde Visual Studio Code mediante el botón de ejecución o la opción **Run Python File**.

## Resultados obtenidos

El programa muestra la información inicial y actualizada de ambas impresoras. La impresora Epson queda con 33 hojas disponibles y 12 páginas impresas. La impresora Canon queda con 32 hojas disponibles y 18 páginas impresas, después de cargar papel.
