#Programa: Actividad4_14.py
"""
Propósito:
    Hacer un programa en Python para contar el número de grupos de tres vocales mayúsculas que están en un 
    fichero de texto, que sólo se recorrerá una vez, formado por vocales mayúsculas y minúsculas, generado por una 
    aplicación de Arduino. El programa contará cuantas veces se repite cada uno de los grupos posibles. 
    Por ejemplo, si en el fichero hay
    uoEEIiAueaouIOuaeeiEiIUuoEeeUaAiUiUEAiuOOuEAuEuOAUuAiaIaUoOoeuoOuuAuooAeAEEeOOOuEoIiEAAIIe
    UEAaie
    la salida del programa seria:
    AEE-->1 AAI-->1 AII-->1 EAA-->1 EEI-->1 OAU-->1 OOO-->1 UEA-->2
    Una vez hecho esto, se solicitará al usuario la combinación de letras mayúsculas que desea buscar y dará como 
    resultado cuantas veces se repite en el texto y donde está en el texto de partida (posición de la primera aparición).
"""
#Autor: Adrián Losada Álvarez
#Fecha: 21/12/2021


#Importación de módulos.
import os
import re

#Creamos la función.
def pide_lineas():

    #Creamos una lista vacía.
    texto = []

    #Solicitamos los datos.
    print("Escriba su texto: (Pulse ENTER dos veces seguidas para finalizar)")
    
    #Creamos un bucle infinito.
    while True:

        linea = input() #Guardamos la línea introducida en una variable.

        if linea: #Si lo introducido contiene algo.
            
            texto.append(linea) #Rellenamos la lista.

        else: #Si lo introducido no contiene nada.

            break #Salimos del bucle.

    texto = "\n".join(texto) #Separamos la lista con separador salto de línea para formar el texto.
    fichero_vocales.write(texto) #Escribimos el texto en el fichero.
    buscar_vocales(texto) #Llamamos a la función para buscar las vocales en el texto.

    #Devolvemos la variable.
    return texto

#Creamos la función.
def buscar_vocales(texto):

    #Definimos las variables.
    vocales = ["A", "E", "I", "O", "U"]
    combinaciones = []
    veces = []

    for i in (vocales):

        for j in (vocales):

            for k in (vocales):

                if (texto.count(i+j+k)): #Miramos si la combinación está en el texto.

                    veces.append(texto.count(i+j+k)) #Guardamos las veces que se repite la combinación actual.
                    combinaciones.append(i+j+k) #Guardamos la combinación.

    #Escribimos las combinaciones y las veces que salen en el archivo.
    for i in range(len(combinaciones)):

        fichero_vocales.write("\n" + str(combinaciones[i]) + " = " + str(veces[i]))

#Creamos la función.
def buscar_combinacion(texto, combinacion):

    posicion = re.search(combinacion, texto) #Obtenemos la posición de la combinación introducida.

    if (posicion == None):

        print("\nNo se ha encontrado la combinacion " + combinacion + " en el texto.") #Mostramos el resultado.

    else:

        posicion_inicio = posicion.start() #Obtenemos la posición del inicio de la combinación.

        print("\nEl inicio de la combinacion " + combinacion + " se encuentra en la posicion " + str(posicion_inicio) + " del texto.") #Mostramos el resultado.


#Programa principal.

#Enunciado.
print("\n*Programa que cuenta el número de grupos de tres vocales mayúsculas seguidas y busca la combinación introducida.*\n")

fichero_vocales = open("vocales.txt", "w") #Abrimos el fichero.

texto = pide_lineas() #Llamamos a la función para solicitar el texto.

fichero_vocales.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_vocales = open("vocales.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_vocales.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_vocales.read())

fichero_vocales.close() #Cerramos el fichero.

## Segunda parte del ejercicio ##

#Petición de datos.
combinacion = str(input("\n¿Qué combinación de letras mayúsculas quiere buscar en el texto?\n"))

#Validamos la combinacion introducida.
if (len(combinacion) != 3):

    print("\nError, introduzca una combinación de letras de longitud 3.")

else:

    buscar_combinacion(texto, str.upper(combinacion)) #Llamamos a la función para buscar en el texto la combinación introducida.

#FIN.
os.system("PAUSE")