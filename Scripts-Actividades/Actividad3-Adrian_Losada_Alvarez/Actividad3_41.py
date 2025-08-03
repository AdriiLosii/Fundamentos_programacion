#Programa: Actividad3_41.py
#Propósito: Escribir una función que reciba una lista y que devuelva otra lista con copias únicas de los elementos de la lista original, es decir, eliminando las repeticiones.
#Autor: Adrián Losada Álvarez
#Fecha: 20/11/2021


#Importación de módulos.
import os
import pandas


#Creamos la función.
def eliminar_repetidos(lista):

    #Realizamos las operaciones.
    lista = pandas.unique(lista)

    #Devolvemos el valor de la variable al programa principal.
    return sorted(lista)


#Enunciado.
print("\n*Programa que elimina los elementos repetidos de una lista dada.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        longitud = int(input("\n¿Cuántos elementos tendrá la lista?\n"))

        lista = [] #Creamos una lista vacía.

        #Solicitamos los datos y rellenamos la lista.
        for i in range (longitud):

            print("\nIntroduzca el elemento",(i + 1),"de la lista: ")
            elemento = float(input())
            lista.append(elemento)

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función para eliminar los elementos repetidos.
lista_sin_repetir = eliminar_repetidos(lista)

#Mostramos los resultados.
print("\nLa lista sin elementos repetidos sería:",lista_sin_repetir,"\n")

#FIN.
os.system("PAUSE")