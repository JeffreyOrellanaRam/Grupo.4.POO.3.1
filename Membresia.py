#Grupo 4 — Gimnasio y membresías
#Lucia Zamora Pluas
#Cristhian Joel Peñafiel Jama
#Abigail Alexandra Sanchez Ramos
#Jeffrey Alex Orellana Ramirez

class Membresia:
    def __init__(self, socio: str, cedula: str, costo_base: float, activa: bool = True):
        self.socio = socio
        self.cedula = cedula
        self.costo_base = costo_base
        self.activa = activa

    @property
    def socio(self) -> str:
        return self._socio

    @socio.setter
    def socio(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("El nombre del socio debe ser un texto válido.")
        self._socio = valor.strip()

    @property
    def cedula(self) -> str:
        return self._cedula

    @cedula.setter
    def cedula(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.isdigit() or len(valor) != 10:
            raise ValueError("La cédula debe contener exactamente 10 dígitos numéricos.")
        self._cedula = valor

    @property
    def costo_base(self) -> float:
        return self._costo_base

    @costo_base.setter
    def costo_base(self, valor: float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("El costo base debe ser mayor que 0.")
        self._costo_base = float(valor)

    @property
    def activa(self) -> bool:
        return self._activa

    @activa.setter
    def activa(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("El estado 'activa' debe ser booleano (True o False).")
        self._activa = valor

    def calcular_costo_mensual(self) -> float:
        if not self._activa:
            return 0.0
        return self._costo_base

    def obtener_beneficios(self) -> list[str]:
        return ["Acceso general al área de pesas y cardio"]

    def __str__(self) -> str:
        estado = "Activa" if self._activa else "Inactiva"
        return (
            f"{self.__class__.__name__} | Socio: {self._socio} ({self._cedula}) | "
            f"Estado: {estado} | Costo mensual: ${self.calcular_costo_mensual():.2f}"
        )
                                                      # ORELLANA                                                                                      from membresia import Membresia


