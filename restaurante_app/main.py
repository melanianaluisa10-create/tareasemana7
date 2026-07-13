from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def mostrar_menu():
    print("========================================")
    print("        SISTEMA DE RESTAURANTE        ")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")

def main():
    sistema = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                print("\n--- Registrar Producto ---")
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                disp_in = input("¿Está disponible? (s/n): ").lower()
                disponible = True if disp_in == 's' else False
                
                nuevo_producto = Producto(nombre, categoria, precio, disponible)
                if sistema.registrar_producto(nuevo_producto):
                    print("Producto registrado exitosamente.\n")
                else:
                    print("Error: El producto ya se encuentra registrado.\n")

            elif opcion == "2":
                print("\n--- Lista de Productos ---")
                lista = sistema.listar_productos()
                if not lista:
                    print("No hay productos registrados.")
                for prod in lista:
                    print(prod.mostrar_informacion())
                print()

            elif opcion == "3":
                print("\n--- Buscar Producto ---")
                nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
                encontrado = sistema.buscar_producto(nombre_buscar)
                if encontrado:
                    print(f"Encontrado -> {encontrado.mostrar_informacion()}\n")
                else:
                    print("Producto no encontrado.\n")

            elif opcion == "4":
                print("\n--- Registrar Cliente ---")
                id_cliente = input("ID Cliente: ")
                nombre = input("Nombre del cliente: ")
                correo = input("Correo electrónico: ")
                
                nuevo_cliente = Cliente(id_cliente, nombre, correo)
                if sistema.registrar_cliente(nuevo_cliente):
                    print("Cliente registrado exitosamente.\n")
                else:
                    print("Error: El ID de cliente ya existe.\n")

            elif opcion == "5":
                print("\n--- Lista de Clientes ---")
                lista = sistema.listar_clientes()
                if not lista:
                    print("No hay clientes registrados.")
                for cli in lista:
                    print(cli.mostrar_informacion())
                print()

            elif opcion == "6":
                print("\n--- Buscar Cliente ---")
                id_buscar = input("Ingrese el ID del cliente a buscar: ")
                encontrado = sistema.buscar_cliente(id_buscar)
                if encontrado:
                    print(f"Encontrado -> {encontrado.mostrar_informacion()}\n")
                else:
                    print("Cliente no encontrado.\n")

            elif opcion == "7":
                print("\nSaliendo del sistema...")
                break
            else:
                print("Opción inválida. Intente del 1 al 7.\n")

        except ValueError as e:
            print(f"Error en la validación: {e}\n")

if __name__ == "__main__":
    main()