#Grupo 4 — Gimnasio y membresías
#Lucia Zamora Pluas
#Cristhian Joel Peñafiel Jama
#Abigail Alexandra Sanchez Ramos
#Jeffrey Alex Orellana Ramirez

from Membresia import Membresia

class MembresiaBasica(Membresia):
    def __init__(
        self,
        socio: str,
        cedula: str,
        costo_base: float,
        horario_diurno: bool = True,
        activa: bool = True,
    ):
        super().__init__(socio, cedula, costo_base, activa)
        self.horario_diurno = horario_diurno

    @property
    def horario_diurno(self) -> bool:
        return self._horario_diurno

    @horario_diurno.setter
    def horario_diurno(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("El atributo 'horario_diurno' debe ser booleano.")
        self._horario_diurno = valor

    def calcular_costo_mensual(self) -> float:
        if not self.activa:
            return 0.0
        # Si entrena fuera de horario diurno, aplica un recargo del 10%
        if not self._horario_diurno:
            return round(self.costo_base * 1.10, 2)
        return round(self.costo_base, 2)

    def obtener_beneficios(self) -> list[str]:
        franja = "horario diurno (06:00 - 14:00)" if self._horario_diurno else "horario extendido con recargo"
        return [
            f"Acceso al gimnasio en {franja}",
            "Uso de casillero diario sujeto a disponibilidad"]