#Programa: Actividad3_25.py
"""
Propósito:
    Haga una función en que tenga como entrada una cadena de caracteres que contenga mayúsculas y minúsculas, y 
    que devuelva el número de veces que se repite cada letra. No tendrás en cuenta la letra ñ ni la Ñ.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/11/2021


#Importación de módulos.
import os

#Creamos la función.
def contar_caracteres(cadena):

    caracteres = ['a', 'á', 'b', 'c', 'd', 'e', 'é', 'f', 'g', 'h', 'i', 'í', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'ó', 'p', 'q', 'r', 's', 't', 'u', 'ü', 'ú', 'v', 'w', 'x', 'y', 'z']

    for i in range(0, len(caracteres)):

        if caracteres[i] in caracteres:

            veces = cadena.count(caracteres[i])

            if (veces > 0):

                print("La letra",caracteres[i],"se repite",veces,"vez/veces.")


#Enunciado.
print("\n*Programa que cuenta las veces que se repite cada letra.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        cadena = str.lower(input("Introduzca la cadena a estudiar: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función para contar los caracteres.
contar_caracteres(cadena)

#FIN.
os.system("PAUSE")