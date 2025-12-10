# Nombre del archivo: 721CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 03/12/2025
# Descripción: Usando como lista los meses del año, genere un programa que
# muestre por pantalla los meses del año y luego de ellos que los muestre
# ordenados alfabéticamente.

# Se crea función para ordenar meses alfabeticamente
def meses_ordenados_alfabeticamente():
    # Se genera lista de meses con .split para generar mas rapido
    meses = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
    # Se ordenan meses alfabeticamente con metodo sorted()
    meses_ordenados = sorted(meses)
    # Se inicializa nuevo array para almacenar lista de meses
    meses_capitalize = []
    # Se realiza iteración para poder escribir en mayuscula la primera letra del mes
    for mes in meses_ordenados:
        mes = mes.title()
        meses_capitalize.append(mes)
    # Se imprime array    
    print(meses_capitalize)

# Se se realiza llamado de función para ejecutar    
meses_ordenados_alfabeticamente()
