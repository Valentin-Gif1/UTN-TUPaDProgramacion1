# Ejercicio 1 - Caja del Kiosco
nombre = input("Ingrese nombre del cliente: ")
while not nombre.isalpha():
    nombre = input("Nombre inválido. Solo letras, sin espacios: ")

cantidad = input("Ingrese cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) == 0:
    cantidad = input("Cantidad inválida. Debe ser un número entero positivo: ")
cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        precio = input(f"Precio inválido. Ingrese un número entero: ")
    precio = int(precio)

    descuento = input(f"Producto {i} - ¿Tiene descuento? (S/N): ")
    while descuento.lower() not in ["s", "n"]:
        descuento = input("Opción inválida. Ingrese S o N: ")

    total_sin_descuento += precio
    if descuento.lower() == "s":
        total_con_descuento += precio * 0.90
    else:
        total_con_descuento += precio

ahorro = total_sin_descuento - total_con_descuento
promedio = float(total_con_descuento) / cantidad

print(f"\nCliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")