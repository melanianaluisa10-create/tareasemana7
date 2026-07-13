from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        # Administración interna de listas de productos y clientes
        self.productos = []
        self.clientes = []

    # --- Métodos de Gestión de Productos ---
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.nombre):
            return False
        self.productos.append(producto)
        return True

    def listar_productos(self):
        return self.productos

    def buscar_producto(self, nombre: str):
        for prod in self.productos:
            if prod.nombre.lower() == nombre.lower():
                return prod
        return None

    # --- Métodos de Gestión de Clientes ---
    def registrar_cliente(self, cliente: Cliente) -> bool:
        if self.buscar_cliente(cliente.id_cliente):
            return False
        self.clientes.append(cliente)
        return True

    def listar_clientes(self):
        return self.clientes

    def buscar_cliente(self, id_cliente: str):
        for cli in self.clientes:
            if cli.id_cliente == id_cliente:
                return cli
        return None