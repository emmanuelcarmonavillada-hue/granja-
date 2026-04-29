"""Sistema de Registro Productivo de Granja.

Aplicacion de consola para registrar animales y su produccion,
mostrar resumen y generar alertas simples.
"""


def pedir_entero(mensaje, minimo=0):
    """Solicita un entero valido mayor o igual al minimo."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < minimo:
                print(f"Ingresa un valor mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Debes ingresar un numero entero.")


def pedir_float(mensaje, minimo=0.0):
    """Solicita un numero decimal valido mayor o igual al minimo."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor < minimo:
                print(f"Ingresa un valor mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Debes ingresar un numero.")


def registrar(granja):
    """Agrega o actualiza los datos de un tipo de animal."""
    print("\n--- Agregar / Actualizar ---")
    print("1. Vacas")
    print("2. Gallinas")
    print("3. Cerdos")
    opcion = input("Selecciona el tipo de animal: ").strip()

    if opcion == "1":
        granja["vacas"]["cantidad"] = pedir_entero("Cantidad de vacas: ", 0)
        granja["vacas"]["leche_diaria"] = pedir_float(
            "Litros de leche por dia (total): ", 0.0
        )
        print("Registro de vacas actualizado.")
    elif opcion == "2":
        granja["gallinas"]["cantidad"] = pedir_entero("Cantidad de gallinas: ", 0)
        granja["gallinas"]["huevos_diarios"] = pedir_entero(
            "Huevos por dia: ", 0
        )
        print("Registro de gallinas actualizado.")
    elif opcion == "3":
        granja["cerdos"]["cantidad"] = pedir_entero("Cantidad de cerdos: ", 0)
        granja["cerdos"]["lechones_mensuales"] = pedir_entero(
            "Lechones por mes: ", 0
        )
        print("Registro de cerdos actualizado.")
    else:
        print("Opcion invalida.")


def resumen(granja):
    """Muestra el resumen de registros y produccion estimada."""
    vacas = granja["vacas"]["cantidad"]
    leche = granja["vacas"]["leche_diaria"]
    gallinas = granja["gallinas"]["cantidad"]
    huevos = granja["gallinas"]["huevos_diarios"]
    cerdos = granja["cerdos"]["cantidad"]
    lechones = granja["cerdos"]["lechones_mensuales"]

    print("\n=== Resumen de la Granja ===")
    print(f"Vacas: {vacas} | Leche/dia: {leche:.2f}")
    print(f"Gallinas: {gallinas} | Huevos/dia: {huevos}")
    print(f"Cerdos: {cerdos} | Lechones/mes: {lechones}")
    print("\n--- Produccion estimada ---")
    print(f"Leche semanal: {leche * 7:.2f} litros")
    print(f"Leche mensual: {leche * 30:.2f} litros")
    print(f"Huevos semanales: {huevos * 7}")
    print(f"Huevos mensuales: {huevos * 30}")
    print(f"Lechones semanales estimados: {lechones / 4:.2f}")
    print(f"Lechones mensuales: {lechones}")


def alertas(granja):
    """Genera alertas basadas en condiciones simples."""
    vacas = granja["vacas"]["cantidad"]
    leche = granja["vacas"]["leche_diaria"]
    gallinas = granja["gallinas"]["cantidad"]
    cerdos = granja["cerdos"]["cantidad"]

    print("\n--- Alertas ---")

    hubo_alerta = False

    if leche < 10:
        print("Produccion baja: la leche por dia esta por debajo del minimo esperado.")
        hubo_alerta = True

    if gallinas < 5:
        print("Pocas gallinas: el numero registrado es muy bajo.")
        hubo_alerta = True

    if cerdos == 0:
        print("Sin registro de cerdos.")
        hubo_alerta = True

    if not hubo_alerta:
        print("No hay alertas activas.")

    print(f"Datos actuales: {vacas} vacas, {gallinas} gallinas, {cerdos} cerdos.")


def mostrar_menu():
    """Muestra el menu principal."""
    print("\n==============================")
    print(" Sistema de Registro de Granja")
    print("==============================")
    print("1. Agregar / Actualizar")
    print("2. Ver Resumen")
    print("3. Ver Alertas")
    print("4. Salir")


def main():
    granja = {
        "vacas": {"cantidad": 0, "leche_diaria": 0.0},
        "gallinas": {"cantidad": 0, "huevos_diarios": 0},
        "cerdos": {"cantidad": 0, "lechones_mensuales": 0},
    }

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            registrar(granja)
        elif opcion == "2":
            resumen(granja)
        elif opcion == "3":
            alertas(granja)
        elif opcion == "4":
            print("Saliendo del sistema. Hasta luego.")
            break
        else:
            print("Opcion invalida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
