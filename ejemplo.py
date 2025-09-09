import math

def calcular_precio_descuento():
    cantidad = int(input("Ingrese la cantidad de licencias a comprar: "))
    precio_base = 50

    descuento = 0
    if cantidad >= 5:
        descuento = 0.30
    elif cantidad >= 3:
        descuento = 0.20

    precio_descuento = precio_base * (1 - descuento)
    total = precio_descuento * cantidad

    print(f"El total a pagar con descuento por {cantidad} licencias es: $ {total:.2f}")

def calcular_volumen():
    radio = float(input("Ingrese el Radio de la esfera: "))
    pi = 3.1416
    volumen = (4/3) * pi * (radio ** 3)
    print(f"El volumen de la esfera es {volumen:.2f}")

def menu():
    while True:
        print("\nMenú:")
        print("1.- Calcular Descuento en Compras de Software")
        print("2.- Calcular el Volumen de una Esfera")
        print("3.- Salir del Programa")

        opcion = input("Seleccione una opción del 1 al 3: ")

        if opcion == "1":
            calcular_precio_descuento()
        elif opcion == "2":
            calcular_volumen()
        elif opcion == "3":
            print("¡Muchas Gracias, Vuelva Pronto!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 3.")

if __name__ == "__main__":
    menu()
