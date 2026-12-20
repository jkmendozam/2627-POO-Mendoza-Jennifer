# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Jennifer Karolina Mendoza Mendoza.

## Descripción

El programa tradicional solicita por teclado el nombre, la especie y la edad de una mascota. Utiliza variables y las funciones `registrar_mascota()` y `mostrar_informacion()` para guardar y presentar los datos.

El programa orientado a objetos utiliza la clase `Mascota` para representar a una mascota con sus atributos y métodos. En `main.py` se crean objetos para una lorita llamada Lulú y un hámster llamado Canelo, y se ejecutan los métodos para mostrar su información y simular sus sonidos.

## Ejecución

Desde la carpeta `Semana_03`, se puede ejecutar el programa tradicional con:

```text
python programacion_tradicional/tradicional.py
```

Luego se deben ingresar el nombre, la especie y la edad cuando el programa lo solicite.

Para ejecutar el programa orientado a objetos, primero entre a la carpeta `programacion_poo`:

```text
cd programacion_poo
python main.py
```

## Reflexión

En la programación tradicional, los datos se manejan principalmente mediante variables y las funciones reciben o utilizan esa información. Es un enfoque sencillo para este programa pequeño.

En la programación orientada a objetos, los datos y las acciones de una mascota se agrupan en la clase `Mascota`. Después se pueden crear objetos con diferentes valores y usar sus métodos. Esto permite organizar mejor la información cuando el programa necesita representar varias mascotas.