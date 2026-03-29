# Ejercicio 5 - La Arena del Gladiador

print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_base = 15
danio_enemigo = 12
turno_gladiador = True

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    if turno_gladiador:
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        if opcion == "1":
            if vida_enemigo < 20:
                danio_final = float(danio_base * 1.5)
                print(f"¡GOLPE CRÍTICO! ¡Atacaste al enemigo por {danio_final} puntos de daño!")
            else:
                danio_final = danio_base
                print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")
            vida_enemigo -= int(danio_final)

        elif opcion == "2":
            print(">> ¡Iniciás una ráfaga de golpes!")
            for golpe in range(3):
                if vida_enemigo > 0:
                    vida_enemigo -= 5
                    print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print(f"¡Te curaste! HP: {vida_jugador} | Pociones restantes: {pociones}")
            else:
                print("¡No quedan pociones!")

        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

        turno_gladiador = True

    if vida_jugador > 0 and vida_enemigo > 0:
        print("\n=== NUEVO TURNO ===")

if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print(f"\nDERROTA. Has caído en combate.")