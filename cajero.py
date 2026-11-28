## Jeffrey Axel Orellana Ramirez
from empleado import Empleado

class Cajero(Empleado):
    def __init__(self, nombre: str, sueldo: float, caja_asignada: int, activo: bool = True):
        super().__init__(nombre, sueldo, activo)
        self.caja_asignada = caja_asignada

    @property
    def sueldo(self):
        return self.__sueldo

    def __str__(self):
        return f"Cajero [nombre: {self.nombre}, sueldo: {self._Empleado__sueldo}, caja: {self.caja_asignada}, activo: {self.activo}]"

    @sueldo.setter
    def sueldo(self, value):
        self._sueldo = value