#Mayra del Pilar Salazar Martinez
#213022_536
#Ingenieria Multimedia
#Código Fuente: PROBLEMA 2 SISTEMA DE VENTAS DE RESTAURANTE

"""Inserte un programa que permita registrar la venta de 6 productos, aplicar descuentos y calcular el valor total"""

#Inicio

menu = [
    [1, "Hamburguesa sencilla", "Hamburguesas", 15000],
    [2, "Hamburguesa doble", "Hamburguesas", 25000],
    [3, "Perro caliente sencillo", "Perros", 15000],
    [4, "Perro caliente doble", "Perros", 25000],
    [5, "Salchipapa sencilla", "Salchipapas", 15000],
    [6, "Salchipapa doble", "Salchipapas", 25000]
]

#variables
descuento = 0.15
umbral = 20000

def calcular_precio_final(producto):

    categoria = producto[2]
    precio_base = producto[3]

    if categoria == "Hamburguesas" and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final



print("===================================")
print("     RESTAURANTE - MENU PRINCIPAL")
print("===================================")

for producto in menu:
    print(producto[0], "-", producto[1],
          "- $", producto[3])

print("-----------------------------------")


venta = []
contador = 0
finalizar = "n"

while finalizar == "n":

    entrada = input(
        "\nIngrese los codigos separados por comas: "
    )

    codigos = entrada.split(",")

    for codigo in codigos:

        try:
            opcion = int(codigo.strip())

            if opcion >= 1 and opcion <= 6:

                producto_seleccionado = menu[opcion - 1]

                venta.insert(contador, producto_seleccionado)

                contador = contador + 1

                print("Producto agregado:",
                      producto_seleccionado[1])

            else:
                print("Codigo no valido. Ingrese un numero del 1 al 6.")

        except ValueError:
            print("Entrada incorrecta. Ingrese codigos numericos.")

    finalizar = input(
        "\n¿Desea finalizar la venta? (s/n): "
    ).lower()

    if finalizar != "s":
        finalizar = "n"


print("\n===================================")
print("          RESUMEN DE VENTA")
print("===================================")

total = 0

for i in range(contador):

    producto = venta[i]

    precio_base = producto[3]
    precio_final = calcular_precio_final(producto)

    print("\nProducto:", producto[1])
    print("Precio base: $", format(precio_base, ",.0f"))
    print("Precio final: $", format(precio_final, ",.0f"))

    total = total + precio_final

print("-----------------------------------")
print("Cantidad de productos:", contador)
print("TOTAL A PAGAR: $", format(total, ",.0f"))
print("===================================")
print("       GRACIAS POR SU COMPRA")
print("===================================")
