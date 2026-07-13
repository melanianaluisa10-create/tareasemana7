from dataclasses import dataclass

@dataclass
class Cliente:
    id_cliente: str
    nombre: str
    correo: str

    def mostrar_informacion(self) -> str:
        return f"ID Cliente: {self.id_cliente} | Nombre: {self.nombre} | Correo: {self.correo}"