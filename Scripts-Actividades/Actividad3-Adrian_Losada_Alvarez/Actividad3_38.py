#Programa: Actividad3_38.py
"""
Propósito:
    Escribe un programa que realice las siguientes operaciones:
    a) Que pida por teclado un número entero n en el intervalo [10, 30]
    que sea múltiplo de 4, comprobando que el dato sea correcto.

    b) Que cree un vector X de dimensión n con elementos xi,
    con i = 1, . . ., n, definidos por la expresión, donde i = 1, . . ., n.
    Visualiza el vector X en la pantalla.

    c) Sea Z la media del vector X. Calcula y visualiza en la pantalla el
     número de los elementos de X que son superiores a la media y la suma de estos.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/11/2021


#Importación de módulos.
import os
from math import sin, e, sqrt
from numpy import mean

#Creamos la función.
def crear_vector(n):

    #Realizamos las operaciones.
    vector_x = [0] * n
    i = 1

    for i in range(1, (n + 1)):

        if ((n / 4) <= i and i < (n / 2)):

            vector_x[i - 1] = (e**(-i**2) * sin(i) * vector_x[(i - 2)])

        else:

            vector_x[i - 1] = sqrt(10 * (i + 1)**3)

    #Devolvemos el valor de la variable al programa principal.
    return vector_x

#Creamos la función.
def calcular_media(vector_x):

    #Calculamos la media.
    media = mean(vector_x)

    #Devolvemos el valor de la variable al programa principal.
    return media

#Creamos la función.
def mostrar_valores_superiores_y_sumar(vector_x, media):

    #Realizamos las operaciones.
    suma = 0

    for i in range(0, len(vector_x)):
        
        if (vector_x[i] > media):

            print(vector_x[i])
            suma = suma + vector_x[i]
    
    return suma

#Enunciado.
print("\n*Programa que realiza operaciones según una expresión dada.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        n = int(input("Introduzca el valor de N. (Debe de estar en el intervalo [10, 30])\n"))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Verificamos que los datos introducidos sean correctos.
if (n < 10 or n > 30):

        print("Error, introduce un valor de N dentro del intervalo [10, 30].")

elif ((n % 4) != 0):

    print("Error, introduce un valor de N que sea múltiplo de 4.")

else: #Si son correctos.

    #Llamamos a la función para crear el vector X.
    vector_x = crear_vector(n)

    #Mostramos el resultado.
    print("\nEl vector X quedaría: \n",vector_x)

    #Llamamos a la función para calcular la media.
    media = calcular_media(vector_x)

    #Mostramos los resultados.
    print("\nSu media sería: ",media,"\n")
    print("Los valores superiores a la media son: ")
    suma = mostrar_valores_superiores_y_sumar(vector_x, media)
    print("\nY la suma de todos ellos da: ",suma,"\n")

#FIN.
os.system("PAUSE")