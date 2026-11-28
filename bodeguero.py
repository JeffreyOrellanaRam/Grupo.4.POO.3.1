# Jeffrey Axel Orellana Ramirez
from empleado import Empleado

class Bodeguero(Empleado):
    def __init__(self, nombre: str, sueldo: float, turno: str, activo: bool = True):
        super().__init__(nombre, sueldo, activo)
        self.turno = turno

    def __str__(self):
        return f"Bodeguero [nombre: {self.nombre}, sueldo: {self._Empleado__sueldo}, turno: {self.turno}, activo: {self.activo}]"