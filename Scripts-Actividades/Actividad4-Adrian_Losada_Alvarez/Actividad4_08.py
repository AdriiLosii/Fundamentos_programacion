#Programa: Actividad4_08.py
"""
Propósito:
    Haga una función que, dada un fichero de caracteres que contiene DNIs con la letra incluida, se valide si la 
    letra corresponde al número de DNI leído, en un fichero de errores.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 17/12/2021


#Importación de módulos.
import os
import sys

#Creamos la función.
def solicitar_DNIs():

    #Solicitamos los datos.
    print("Escriba los DNIs, con la letra incluída: (Pulse ENTER dos veces seguidas para finalizar)")
    
    #Creamos un bucle infinito.
    while True:

        linea = str.upper(input()) #Guardamos la línea introducida en una variable.
        linea = linea.replace(" ","") #Eliminamos los espacios en blanco.
        fichero_DNIs.write(linea)

        if linea: #Si lo introducido contiene algo.
            
            linea = validar_DNI(linea) #Llamamos a la función para validar los DNIs introducidos.
            linea = comprobar_letra_DNI(linea) #Llamamos a la función para validar la letras de los DNIs introducidos.

        else: #Si lo introducido no contiene nada.

            break

#Creamos la función.
def validar_DNI(DNI):

    if (len(DNI) == 9): #Comprobamos que el DNI esté formado por 9 caracteres (incluyendo la letra).

        return DNI #Devolvemos la variable.
    
    else:

        print("Error, introduzca un DNI válido.") #Mostramos el error en la terminal.

        fichero_DNIs.write("\t Error, el formato del DNI introducido es incorrecto.") #Escribimos el error en el fichero.

        #Mostramos el contenido del fichero.
        print("Contenido del fichero: \n")
        fichero_DNIs.seek(0) #Posicionamos el cursor al principio del archivo.
        print(fichero_DNIs.read())

        fichero_DNIs.close() #Cerramos el fichero.

        #Finalizamos el programa.
        os.system("PAUSE")
        sys.exit()

#Creamos la función.
def comprobar_letra_DNI(DNI):

    DNI_sin_letra = '' #Creamos una variable "vacía".

    #Creamos una nueva variable con el DNI sin la letra.
    for i in range(len(DNI) - 1):

        DNI_sin_letra = DNI_sin_letra + DNI[i]
    
    DNI_sin_letra = int(DNI_sin_letra) #Convertimos a entero.
    
    #Creamos la lista de las letras de DNI.
    letras_DNI = ["T", "R", "W", "A", "G", "M", "Y", "F", "P", "D", "X", "B", "N", "J", "Z", "S", "Q", "V", "H", "L", "C", "K", "E", "T"]

    #Obtenemos la letra correspondiente al DNI.
    letra_DNI_calculada = letras_DNI[DNI_sin_letra % 23]

    #Obtenemos la letra del DNI introducido.
    letra_DNI_introducida = DNI[8]
    
    #Comprobamos si las letras coinciden o no.
    if (letra_DNI_introducida == letra_DNI_calculada):

        fichero_DNIs.write("\t DNI correcto. \n")

    else:

        fichero_DNIs.write("\t DNI incorrecto, la letra correspondiente seria: " + letra_DNI_calculada + "\n")


#Programa principal.

#Enunciado.
print("\n*Programa que valida los DNIs introducidos.*\n")

fichero_DNIs = open("DNIs.txt", "w+") #Abrimos el fichero.

#Llamamos a la función para solicitad los DNIs.
solicitar_DNIs()

#Mostramos el contenido del fichero.
print("Contenido del fichero: \n")
fichero_DNIs.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_DNIs.read())

#FIN.
fichero_DNIs.close() #Cerramos el fichero.

os.system("PAUSE")