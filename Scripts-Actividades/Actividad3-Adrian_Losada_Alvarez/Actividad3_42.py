#Programa: Actividad3_42.py
#Propósito: Escribir funciones para calcular la media, varianza y moda de un vector de datos numéricos. Comprobar el resultado usando unos valores de prueba adecuados.
#Autor: Adrián Losada Álvarez
#Fecha: 20/11/2021


#Importación de módulos.
import os
import numpy as np
from scipy import stats


#Creamos la función.
def calcular_media(vector):

    #Realizamos las operaciones.
    media = vector.mean()

    return media

#Creamos la función.
def calcular_varianza(vector):

    #Realizamos las operaciones.
    varianza = vector.std()

    return varianza

#Creamos la función.
def calcular_moda(vector):

    #Realizamos las operaciones.
    moda, veces = stats.mode(vector)

    return moda[0], veces[0]


#Enunciado.
print("\n*Programa que calcula la media, varianza y moda de un vector de datos numéricos dado.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        longitud = int(input("\n¿Cuántos elementos tendrá el vector?\n"))

        vector = [] #Creamos una lista vacía.

        #Solicitamos los datos y rellenamos la lista.
        for i in range (longitud):

            print("\nIntroduzca el número",(i + 1),"del vector: ")
            número = float(input())
            vector.append(número)

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Convertimos el vector a array.
vector = np.array(vector)

#Importamos la función para calcular la media.
media = calcular_media(vector)

#Importamos la función para calcular la varianza.
varianza = calcular_varianza(vector)

#Importamos la función para calcular la moda.
moda, veces = calcular_moda(vector)

#Mostramos los resultados.
print("La media del vector es:",media)
print("La varianza del vector es:",varianza)
print("La moda del vector es:",moda,"y se repite:",veces,"veces.")

#FIN.
os.system("PAUSE")