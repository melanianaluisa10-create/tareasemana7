
# Sistema de Restaurante

## Nombre del estudiante

Melani Samanta Analuisa Muncha

## Descripción

Este proyecto permite administrar productos y clientes de un restaurante mediante un menú interactivo desarrollado en Python.

## Estructura del proyecto

- modelos
  - producto.py
  - cliente.py

- servicios
  - restaurante.py

- main.py

## Constructor

La clase Producto utiliza un constructor (__init__) para inicializar sus atributos.

## Property y Setter

Se implementan @property y @setter para controlar el acceso y validar los atributos del producto.

## Dataclass

La clase Cliente utiliza @dataclass para simplificar la creación de objetos.

## Menú interactivo

El sistema solicita los datos mediante input(), crea objetos dinámicamente y permite registrar, listar y buscar productos y clientes.

## Reflexión

La creación dinámica de objetos permite que el sistema sea flexible, ya que los datos son ingresados por el usuario durante la ejecución del programa y no están definidos previamente en el código.