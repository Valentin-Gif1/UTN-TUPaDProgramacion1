# Ejercicio 3 - Agenda de Turnos con Nombres

nombre_operador = input("Ingrese nombre del operador: ")
while not nombre_operador.isalpha():
    nombre_operador = input("Nombre inválido. Solo letras: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""
while opcion != "5":
    print("\n1) Reservar  2) Cancelar  3) Ver agenda  4) Resumen  5) Cerrar")
    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción inválida.")
        opcion = input("Opción: ")

    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Nombre inválido. Solo letras: ")

        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: ese paciente ya tiene turno en Lunes.")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado en Lunes 1.")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado en Lunes 2.")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado en Lunes 3.")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado en Lunes 4.")
            else:
                print("No hay turnos disponibles en Lunes.")

        elif dia == "2":
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: ese paciente ya tiene turno en Martes.")
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado en Martes 1.")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado en Martes 2.")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado en Martes 3.")
            else:
                print("No hay turnos disponibles en Martes.")

    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            paciente = input("Nombre inválido. Solo letras: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado.")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado.")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado.")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado.")
            else:
                print("Error: paciente no encontrado en Lunes.")

        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado.")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado.")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado.")
            else:
                print("Error: paciente no encontrado en Martes.")

    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("--- Agenda Lunes ---")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")
            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")
            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")
            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        elif dia == "2":
            print("--- Agenda Martes ---")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")
            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")
            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    elif opcion == "4":
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        print(f"\nLunes:  {ocupados_lunes} ocupados, {4 - ocupados_lunes} disponibles")
        print(f"Martes: {ocupados_martes} ocupados, {3 - ocupados_martes} disponibles")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate entre Lunes y Martes")

    elif opcion == "5":
        print("Sistema cerrado.")