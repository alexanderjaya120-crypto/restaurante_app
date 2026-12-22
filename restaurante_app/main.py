# Punto de arranque del programa
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el servicio principal
    restaurante = Restaurante("La sazón de DIEGUITO")

    # 2. Crear objetos de tipo Producto
    alitas  = Producto("Alitas  BBQ", "Plato fuerte", 3.50)
    seco = Producto("Costillas de cerdo al estilo hawuaiano", "Plato fuerte", 4.00)
    jugo = Producto("Limonada de fresa", "Bebida", 1.25)
    jugo2 = Producto("Limonada de menta", "Bebida", 1.50)
    # 3. Crear objetos de tipo Cliente (datos de ejemplo)
    ana = Cliente("Ana Pérez", "ana@gmail.com", "0987654321")
    luis = Cliente("Luis Torres", "luis@yahoo.com", "0923548410")

    # 4. Agregar los objetos al servicio
    restaurante.agregar_producto(alitas)
    restaurante.agregar_producto(seco)
    restaurante.agregar_producto(jugo)
    restaurante.agregar_producto(jugo2)
    restaurante.agregar_cliente(ana)
    restaurante.agregar_cliente(luis)

    # 5. Mostrar la información registrada
    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    # 6. Demostrar los métodos que modifican objetos
    print("\n--- ACTUALIZACIONES ---")
    seco.cambiar_disponibilidad(False)
    luis.actualizar_telefono("0923568910")
    print(seco)
    print(luis)


# Ejecuta main() solo si este archivo se corre directamente
if __name__ == "__main__":
    main()
