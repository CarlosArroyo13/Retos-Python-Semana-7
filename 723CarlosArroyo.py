# Nombre del archivo: 723CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 03/12/2025
# Descripción: Modifique el programa de Python del punto dos para el usuario
# pueda ingresar un nombre o dos y los apellidos de la persona y que el programa
# los lea, los muestre y los ordene alfabéticamente.

# Se genera función para ordenar nombres y apellidos alfabeticamente
def ordenar_nombres():

   # Se genera ciclo para evitar valores erroneós
    while True:
        try:
            cantidad = int(input("Cuantos nombres deseas añadir: "))
            if cantidad <= 1:
                print("El valor debe corresponder a un número mayor a uno. Intente de nuevo")
                continue
            break
        except ValueError:
            print("Dato incorrecto, el valor debe ser númerico. Intenta de nuevo.")

    array_nombres = []
    # Se generan ciclos dentro de ciclo para evitar ingresar valores erroneós
    while cantidad > 0:

        while True:
            nombre = input("Ingrese nombre: ").title()

            # Se imprime error si el valor no es una cadena de texto
            if not nombre.isalpha():
                print("Los valores deben ser de tipo texto. Intente de nuevo.")
            else:
                break

        while True:
            apellido = input("Ingrese apellido: ").title()

            # Se imprime error si el valor no es una cadena de texto
            if not apellido.isalpha():
                print("Los valores deben ser de tipo texto. Intente de nuevo.")
            else:
                break

        # Se unen apellido y nombre 
        nombre_apellido = " ".join([nombre, apellido])
        # Se añade al array nombre completo
        array_nombres.append(nombre_apellido)
        cantidad -= 1 
    
    print("\nNombres ordenados alfabeticamente: \n")
    # Se imprime en lista con formato el orden de los nombres alfabeticamente.
    for i, el in enumerate(sorted(array_nombres)):
        print(f"{i + 1}.-{el}")

# Se realiza llamado de función para ejecución
ordenar_nombres()
