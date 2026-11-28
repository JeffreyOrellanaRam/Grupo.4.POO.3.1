#Grupo 4 — Gimnasio y membresías
#Lucia Zamora Pluas
#Cristhian Joel Peñafiel Jama
#Abigail Alexandra Sanchez Ramos
#Jeffrey Alex Orellana Ramirez

from Membresia import Membresia


class MembresiaPremium(Membresia):
    RECARGO_CLASES_GRUPALES = 15.0
    RECARGO_SAUNA = 10.0

    def __init__(
        self,
        socio: str,
        cedula: str,
        costo_base: float,
        activa: bool = True,
        clases_grupales: bool = True,
        acceso_sauna: bool = False,
    ):
        super().__init__(socio, cedula, costo_base, activa)
        self.clases_grupales = clases_grupales
        self.acceso_sauna = acceso_sauna

    @property
    def clases_grupales(self) -> bool:
        return self._clases_grupales

    @clases_grupales.setter
    def clases_grupales(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("clases_grupales debe ser un valor booleano (True o False).")
        self._clases_grupales = valor

    @property
    def acceso_sauna(self) -> bool:
        return self._acceso_sauna

    @acceso_sauna.setter
    def acceso_sauna(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("acceso_sauna debe ser un valor booleano (True o False).")
        self._acceso_sauna = valor

    def calcular_costo_mensual(self) -> float:
        if not self.activa:
            return 0.0

        total = float(self.costo_base)
        if self._clases_grupales:
            total += self.RECARGO_CLASES_GRUPALES
        if self._acceso_sauna:
            total += self.RECARGO_SAUNA
        return round(total, 2)

    def obtener_beneficios(self) -> list[str]:
        beneficios = ["Acceso a instalaciones del gimnasio"]
        if self._clases_grupales:
            beneficios.append("Clases grupales")
        if self._acceso_sauna:
            beneficios.append("Acceso a sauna")
        return beneficios

    def __str__(self) -> str:
        estado = "Activa" if self.activa else "Inactiva"
        return (
            f"{super().__str__()} | Tipo: Premium | Estado: {estado} | "
            f"Clases grupales: {self._clases_grupales} | Sauna: {self._acceso_sauna} | "
            f"Costo mensual: ${self.calcular_costo_mensual():.2f}"
        )


if __name__ == "__main__":
    premium_1 = MembresiaPremium(
        socio="Valeria Mendoza",
        cedula="0923456789",
        costo_base=35.0,
        activa=True,
        clases_grupales=True,
        acceso_sauna=True,
    )
    print(premium_1)
    print("Beneficios:", premium_1.obtener_beneficios())

    # Probando setter
    premium_1.acceso_sauna = False
    print("Tras desactivar sauna -> Costo mensual:", f"${premium_1.calcular_costo_mensual():.2f}")
    print("Beneficios actualizados:", premium_1.obtener_beneficios())