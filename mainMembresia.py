#Grupo 4 — Gimnasio y membresías
#Lucia Zamora Pluas
#Cristhian Joel Peñafiel Jama
#Abigail Alexandra Sanchez Ramos
#Jeffrey Alex Orellana Ramirez

from Membresia import Membresia
from MembresiaBasica import MembresiaBasica
from membresia_premium import MembresiaPremium
from membresia_vip import MembresiaVip


def imprimir_ficha(plan: Membresia) -> None:
    print("-" * 55)
    print(plan)
    print("Incluye:")
    for item in plan.obtener_beneficios():
        print(f"  * {item}")


def main() -> None:
    print("CONTROL DE MEMBRESIAS - GIMNASIO (GRUPO 4)\n")

    # Creamos un ejemplo de cada clase para probar que todo levante bien
    plan_general = Membresia("Carlos Vera", "0912345678", 25.0, activa=True)
    plan_basico = MembresiaBasica("Lucia Zamora", "0922334455", 25.0, horario_diurno=True, activa=True)
    plan_premium = MembresiaPremium(
        "Abigail Sanchez",
        "0933445566",
        35.0,
        activa=True,
        clases_grupales=True,
        acceso_sauna=True,
    )
    plan_vip = MembresiaVip(
        "Cristhian Peñafiel",
        "0944556677",
        50.0,
        activa=True,
        sesiones_entrenador=2,
        pases_invitado=1,
        incluye_nutricion=True,
    )

    lista_planes: list[Membresia] = [plan_general, plan_basico, plan_premium, plan_vip]

    # Aqui se ve el polimorfismo: cada objeto responde distinto al mismo metodo
    print("--- Resumen inicial de socios ---")
    for plan in lista_planes:
        imprimir_ficha(plan)

    # Probamos cambiar valores usando los setters para ver si recalculan bien
    print("\n--- Cambios en los planes ---")
    plan_basico.horario_diurno = False  # pasa a horario extendido (+10%)
    print(f"Basica con horario extendido: ${plan_basico.calcular_costo_mensual():.2f}")

    plan_premium.acceso_sauna = False  # quitamos sauna (-$10)
    print(f"Premium sin sauna: ${plan_premium.calcular_costo_mensual():.2f}")

    plan_vip.sesiones_entrenador = 4
    plan_vip.pases_invitado = 3
    print(f"VIP con 4 sesiones y 3 pases: ${plan_vip.calcular_costo_mensual():.2f}")

    plan_general.activa = False  # al desactivarse deberia cobrar 0
    print(f"General inactiva: ${plan_general.calcular_costo_mensual():.2f}")

    # Extra: total recaudado y cuantos socios siguen activos
    total_mes = sum(p.calcular_costo_mensual() for p in lista_planes)
    activos = sum(1 for p in lista_planes if p.activa)
    print(f"\nSocios activos: {activos}/{len(lista_planes)}")
    print(f"Total mensual estimado: ${total_mes:.2f}")

    # Validaciones: comprobamos que salten las excepciones cuando metemos datos malos
    print("\n--- Pruebas de error (deben fallar controlado) ---")
    pruebas_incorrectas = [
        ("cedula corta", lambda: Membresia("Ana Ruiz", "12345", 25.0)),
        ("precio en cero o negativo", lambda: Membresia("Ana Ruiz", "0955667788", -5.0)),
        ("sesiones negativas", lambda: MembresiaVip("Ana Ruiz", "0955667788", 50.0, sesiones_entrenador=-2)),
        ("sauna no booleano", lambda: MembresiaPremium("Ana Ruiz", "0955667788", 35.0, acceso_sauna="no")),
    ]

    for etiqueta, fn in pruebas_incorrectas:
        try:
            fn()
        except (ValueError, TypeError) as ex:
            print(f"OK ({etiqueta}) -> {ex}")


if __name__ == "__main__":
    main()