#Grupo 4 — Gimnasio y membresías
#Lucia Zamora Pluas
#Cristhian Joel Peñafiel Jama
#Abigail Alexandra Sanchez Ramos
#Jeffrey Alex Orellana Ramirez

from Membresia import Membresia

class MembresiaVip(Membresia):
    COSTO_POR_SESION_ENTRENADOR = 10.0
    COSTO_POR_PASE_INVITADO = 7.0
    RECARGO_NUTRICION = 20.0

    def __init__(
        self,
        socio: str,
        cedula: str,
        costo_base: float,
        activa: bool = True,
        sesiones_entrenador: int = 2,
        pases_invitado: int = 2,
        incluye_nutricion: bool = True,
    ):
        super().__init__(socio, cedula, costo_base, activa)
        self.sesiones_entrenador = sesiones_entrenador
        self.pases_invitado = pases_invitado
        self.incluye_nutricion = incluye_nutricion

    @property
    def sesiones_entrenador(self) -> int:
        return self._sesiones_entrenador

    @sesiones_entrenador.setter
    def sesiones_entrenador(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("sesiones_entrenador debe ser un entero mayor o igual a 0.")
        self._sesiones_entrenador = valor

    @property
    def pases_invitado(self) -> int:
        return self._pases_invitado

    @pases_invitado.setter
    def pases_invitado(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("pases_invitado debe ser un entero mayor o igual a 0.")
        self._pases_invitado = valor

    @property
    def incluye_nutricion(self) -> bool:
        return self._incluye_nutricion

    @incluye_nutricion.setter
    def incluye_nutricion(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise TypeError("incluye_nutricion debe ser un valor booleano (True o False).")
        self._incluye_nutricion = valor

    def calcular_costo_mensual(self) -> float:
        if not self.activa:
            return 0.0

        total = (
            float(self.costo_base)
            + (self._sesiones_entrenador * self.COSTO_POR_SESION_ENTRENADOR)
            + (self._pases_invitado * self.COSTO_POR_PASE_INVITADO)
        )
        if self._incluye_nutricion:
            total += self.RECARGO_NUTRICION
        return round(total, 2)

    def obtener_beneficios(self) -> list[str]:
        beneficios = ["Acceso total a instalaciones del gimnasio"]
        if self._sesiones_entrenador > 0:
            beneficios.append(f"{self._sesiones_entrenador} sesión(es) con entrenador personal")
        if self._pases_invitado > 0:
            beneficios.append(f"{self._pases_invitado} pase(s) para invitado")
        if self._incluye_nutricion:
            beneficios.append("Plan de nutrición")
        return beneficios

    def __str__(self) -> str:
        estado = "Activa" if self.activa else "Inactiva"
        return (
            f"{super().__str__()} | Tipo: VIP | Estado: {estado} | "
            f"Sesiones entrenador: {self._sesiones_entrenador} | "
            f"Pases invitado: {self._pases_invitado} | Nutrición: {self._incluye_nutricion} | "
            f"Costo mensual: ${self.calcular_costo_mensual():.2f}"
        )


if __name__ == "__main__":
    vip_1 = MembresiaVip(
        socio="Diego Andrade",
        cedula="1309876543",
        costo_base=50.0,
        activa=True,
        sesiones_entrenador=3,
        pases_invitado=2,
        incluye_nutricion=True,
    )
    print(vip_1)
    print("Beneficios:", vip_1.obtener_beneficios())

    vip_1.sesiones_entrenador = 5
    vip_1.pases_invitado = 4
    print("Tras actualizar sesiones y pases -> Costo mensual:", f"${vip_1.calcular_costo_mensual():.2f}")
    print("Beneficios actualizados:", vip_1.obtener_beneficios())