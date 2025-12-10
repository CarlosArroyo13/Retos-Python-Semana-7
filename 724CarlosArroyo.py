# Nombre del archivo: 724CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 03/12/2025
# Descripción: Escriba un programa que lea un archivo CSV (nombres1.csv que
# contiene un nombre y una dirección de correo electrónico, y que muestre los
# datos que leyó en pantalla mientras los va escribiendo en un nuevo archivos
# CSV (nombres2.csv).

import csv

archivo =r"C:\Users\charl\OneDrive\Documentos\Tiffin University\16.Fundamentos de la programación\Semana 7\Retos-Python-Semana-7\nombres1.csv"
new_file = r"C:\Users\charl\OneDrive\Documentos\Tiffin University\16.Fundamentos de la programación\Semana 7\Retos-Python-Semana-7\nombres2.csv"

header = "Nombre,Apellido,Correo"

filas_limpias = []

with open(archivo, "r", encoding="utf-8-sig") as file:
    contenido = csv.reader(file)
    for fila in contenido:
        fila_limpia = [caracter.replace(" ", "").strip() for caracter in fila]
        if fila_limpia:
            filas_limpias.append(fila_limpia)

with open(new_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([header])
    for fila in filas_limpias:
        writer.writerow(fila)
       


