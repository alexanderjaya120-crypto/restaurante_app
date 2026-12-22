class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        # Listas donde se guardan los objetos registrados
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\n--- PRODUCTOS ---")
        if not self.productos:
            print("No hay productos registrados.")
        for producto in self.productos:
            print(producto)  # Usa el método __str__ de Producto

    def mostrar_clientes(self):
        print("\n--- CLIENTES ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        for cliente in self.clientes:
            print(cliente)  # Usa el método __str__ de Cliente

    def __str__(self):
        return (f"Restaurante {self.nombre}: {len(self.productos)} productos "
                f"y {len(self.clientes)} clientes registrados")
