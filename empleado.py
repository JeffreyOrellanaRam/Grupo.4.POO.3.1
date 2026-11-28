#Jeffrey Axel Orellana Ramirez
class Empleado:
    def __init__(self, nombre: str, sueldo: float, activo: bool):
        self.nombre = nombre
        self.__sueldo = sueldo
        self.activo = activo

    @property
    def sueldo(self):
        return self.__sueldo

    @sueldo.setter
    def set_sueldo(self, nuevo_sueldo):
        if nuevo_sueldo > 0:
            self.__sueldo = nuevo_sueldo
        else:
            print(f"Error: El sueldo para {self.nombre} debe ser mayor que 0.")

    def dar_de_baja(self):
        self.activo = False
        print(f"El empleado {self.nombre} ha sido dado de baja.")

    def __str__(self):
        return f"Empleado [nombre: {self.nombre}, sueldo: {self.__sueldo}, activo: {self.activo}]"