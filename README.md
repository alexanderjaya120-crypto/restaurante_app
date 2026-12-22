# Sistema de gestión de restaurante

**Estudiante:** DIEGO ALEXANDER CHICAIZA JAYA

## Descripción
Sistema básico en Python que aplica Programación Orientada a Objetos para registrar
los productos y clientes de un restaurante, mostrar su información en consola y
actualizar la disponibilidad de un producto y el teléfono de un cliente.

## Estructura del proyecto
```
restaurante_app/main.py 
├── modelos/
│   ├── producto.py      # Clase Producto
│   └── cliente.py       # Clase Cliente
├── servicios/
│   └── restaurante.py   # Clase Restaurante
└── main.py              # Punto de arranque
```
- **modelos/**: clases que representan las entidades y sus datos.
- **servicios/**: la clase que administra los productos y clientes.
- **main.py**: crea los objetos, los registra en el servicio y muestra los resultados.

## Ejecución
```
cd restaurante_app
python main.py
```

## Reflexión
Dividir el programa en módulos permite encontrar y corregir errores con más facilidad,
porque cada archivo tiene una sola responsabilidad. Si cambia la forma de representar
un producto, se modifica `producto.py` sin reescribir el resto. Separar modelos,
servicios y ejecución también hace que el código sea más claro, reutilizable y
sencillo de ampliar.
