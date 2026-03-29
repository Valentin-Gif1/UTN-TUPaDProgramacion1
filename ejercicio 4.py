# Ejercicio 4 - Escape Room: La Bóveda

nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Nombre inválido. Solo letras: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:

    print(f"\n--- Estado ---")
    print(f"Agente: {nombre}")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Alarma: {alarma} | Código parcial: {codigo_parcial}")

    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. DERROTA.")
        bloqueado = True
        break

    print("\n1) Forzar cerradura  2) Hackear panel  3) Descansar")
    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: opción inválida.")
        opcion = input("Opción: ")

    if opcion == "1":
        forzar_seguidas += 1

        if forzar_seguidas == 3:
            energia -= 20
            tiempo -= 2
            print("La cerradura se trabó. Alarma activada.")
            alarma = True
            forzar_seguidas = 0
        else:
            if energia < 40:
                print("¡Riesgo de alarma!")
                numero = input("Ingrese un número (1-3): ")
                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    print("Error: ingrese un número entre 1 y 3.")
                    numero = input("Ingrese un número (1-3): ")
                energia -= 20
                tiempo -= 2
                if numero == "3":
                    alarma = True
                    print("Alarma activada.")
                else:
                    if cerraduras_abiertas < 3:
                        cerraduras_abiertas += 1
                        print(f"Cerradura abierta. Total: {cerraduras_abiertas}/3")
            else:
                energia -= 20
                tiempo -= 2
                if cerraduras_abiertas < 3:
                    cerraduras_abiertas += 1
                    print(f"Cerradura abierta. Total: {cerraduras_abiertas}/3")

    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0
        print("Hackeando panel...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Paso {paso}/4 - Código parcial: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(f"Código completo. Cerradura abierta. Total: {cerraduras_abiertas}/3")

    elif opcion == "3":
        forzar_seguidas = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("Alarma activa: -10 energía extra.")
        print(f"Descansaste. Energía: {energia}")

if cerraduras_abiertas == 3:
    print(f"\n¡VICTORIA! Abriste la bóveda, agente {nombre}!")
elif bloqueado:
    print(f"\nDERROTA. Sistema bloqueado por alarma.")
elif energia <= 0:
    print(f"\nDERROTA. Sin energía.")
elif tiempo <= 0:
    print(f"\nDERROTA. Sin tiempo.")