class Producto:
    """Representa un plato o bebida del restaurante."""

    def __init__(self, nombre, categoria, precio, disponible=True):
        # Atributos propios de cada producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible):
        # Permite marcar el producto como disponible o agotado
        self.disponible = disponible

    def __str__(self):
        # Texto que se muestra al imprimir el objeto con print()
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"
