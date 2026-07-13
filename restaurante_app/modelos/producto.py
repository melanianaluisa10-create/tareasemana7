class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        # Inicializa a través de los setters para asegurar la validación desde el nacimiento del objeto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # Propiedad: nombre
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor

    # Propiedad: categoria
    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str):
        if not valor.strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = valor

    # Propiedad: precio
    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float):
        if valor <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero.")
        self._precio = valor

    # Propiedad: disponible
    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool):
        if not isinstance(valor, bool):
            raise ValueError("El estado disponible debe ser un valor booleano.")
        self._disponible = valor

    # Método para mostrar la información solicitada en la rúbrica
    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"