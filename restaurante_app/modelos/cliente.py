class Cliente:
    """Representa a una persona que consume en el restaurante."""

    def __init__(self, nombre, correo, telefono):
        # Datos de contacto del cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono):
        # Modifica el número de contacto del cliente
        self.telefono = nuevo_telefono

    def __str__(self):
        return f"{self.nombre} | Correo: {self.correo} | Teléfono: {self.telefono}"
