# Nombre del archivo: 722CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 03/12/2025
# Descripción: Modifique el programa del punto uno, para que lea los nombres
# introducidos por el usuario, para que los muestre por pantalla y luego los
# muestre ordenados alfabéticamente.

# Se genera nueva excepción para ingresar unicamente valores contenidos en el array.
class MesInvalido(Exception):
    mes = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

# Se genera función que maneja excepciones y ordena alfabeticamente los meses.
def ordenar_meses():
    # Se genera ciclo while con excepciones para introducir cantidad númerica correspondiente.
    while True:
        try:
            cantidad = int(input("Cuantos meses deseas añadir: "))
            if cantidad <= 0 or cantidad > 12 or cantidad == 1:
                print("El valor debe corresponder a un número total de la cantidad de los meses del año, ademas de ser mayor a 1.")
                continue
            break
        except ValueError:
            print("Dato incorrecto, el valor debe ser númerico. Intenta de nuevo.")
    # Se inicializa nueva variable para contener array con valores alfabeticamente ordenados.    
    array_meses = []
    # Se ejecuta ciclo While con excepciones para evitar datos erroneos por el usuario.
    while cantidad > 0:
        try:
            mes = input("Ingrese un mes del año: ").lower()

            if mes not in MesInvalido.mes:
                raise MesInvalido

            # Se añaden valores al nuevo array.
            array_meses.append(mes)
            print(f"\nEl mes de {mes} fue añadido correctamente.")
            cantidad -= 1 

        # Se ejecuta nueva excepción generada.    
        except MesInvalido:
            print("Lo siento el dato no corresponde a ningún mes del año. Intenta de nuevo")
    # Se imprimen nuevos valores y se ejecuta metodo sorted para ordenar alfabeticamente        
    print("\nMeses ordenados alfabeticamente: \n", sorted(array_meses))

# Se realiza llamado de función para su ejecucuón.
ordenar_meses()
