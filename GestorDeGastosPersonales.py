gastos = []


def agregar_gasto():
    descripcion = input("Descripción del gasto: ")


    while True:
        try:
            monto = float(input("Monto ($): "))
            if monto > 0:
                break
            else:
                print("El monto debe ser mayor que 0.")
        except ValueError:
            print("Eso no es un número. Intenta otra vez.")

    categoria = input("Categoría (Comida/Transporte/Ocio/Otros): ")

    gasto = {
        "descripcion": descripcion,
        "monto": monto,
        "categoria": categoria,
    }
    gastos.append(gasto)
    print("-> Gasto registrado con éxito.")


def mostrar_gastos():
    if len(gastos) == 0:
        print("No hay gastos registrados.")
    else:
        numero = 1
        for gasto in gastos:
            print(numero, "-", gasto["descripcion"], "- $", gasto["monto"], "-", gasto["categoria"])
            numero = numero + 1


def filtrar_por_categoria():
    categoria = input("¿Qué categoría quieres ver? ")
    encontrados = 0
    for gasto in gastos:
        if gasto["categoria"].lower() == categoria.lower():
            print(gasto["descripcion"], "- $", gasto["monto"])
            encontrados = encontrados + 1
    if encontrados == 0:
        print("No hay gastos en esa categoría.")


def calcular_resumen():
    total = 0
    por_categoria = {}

    for gasto in gastos:
        total = total + gasto["monto"]
        categoria = gasto["categoria"]
        if categoria in por_categoria:
            por_categoria[categoria] = por_categoria[categoria] + gasto["monto"]
        else:
            por_categoria[categoria] = gasto["monto"]

    print("--- RESUMEN DE GASTOS ---")
    print("Total general: $", total)
    for categoria in por_categoria:
        print("*", categoria, ": $", por_categoria[categoria])


while True:
    print()
    print("=== GESTOR DE GASTOS ===")
    print("1. Registrar gasto")
    print("2. Ver todos los gastos")
    print("3. Filtrar por categoría")
    print("4. Ver resumen total")
    print("5. Salir")

    try:
        opcion = int(input("Elige una opción: "))
    except ValueError:
        print("Escribe un número del 1 al 5.")
        continue

    if opcion == 1:
        agregar_gasto()
    elif opcion == 2:
        mostrar_gastos()
    elif opcion == 3:
        filtrar_por_categoria()
    elif opcion == 4:
        calcular_resumen()
    elif opcion == 5:
        print("¡Hasta pronto!")
        break
    else:
        print("Esa opción no existe.")