#Programa: Actividad3_36.py
"""
Propósito:
    Escribimos un pequeño programa que simula la compra automática de participaciones para la lotería Primitiva (pero 
    con solamente 6 números, sin complementario ni reintegro). Queremos que el programa esté estructurado y use funciones 
    cuando sea oportuno (típicas situaciones son, como hemos visto, realizar la entrada de datos del usuario, realizar un cómputo
    necesario, o visualizar los datos de la salida).
    El funcionamiento del programa debe ser:

    • El programa principal pide repetitivamente un número entero preguntando cuántas apuestas se quiere jugar. Están 
    permitidos solamente valores de 1 a 6, una entrada de 0 debe terminar el programa.

    • Dado este número de apuestas, el programa genera tantas combinaciones de 6 números aleatorios (pero diferentes) 
    entre 1 y 49 como ha indicado el usuario.

    • Se escribe cada apuesta en la pantalla con una línea indicando el número de la apuesta y los seis números, por 
    ejemplo (para tres apuestas):
    1 --> [5, 24, 33, 34, 39, 49]
    2 --> [1, 2, 24, 39, 44, 47]
    3 --> [15, 31, 32, 37, 44, 46]
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/11/2021


#Importación de módulos.
import os
from random import randint


#Creamos la función.
def mostrar_apuestas(participaciones):

    i = 0

    #Mostramos los resultados.
    print("\nTus boletos son: ")
    while (i < participaciones):

        print((i + 1),"-->",generar_numeros()) #Llamamos a la función para crear las listas con los números aleatorios y mostramos el resultado.
        i = i + 1

#Creamos la función.
def generar_numeros():

    numeros_aleatorios = [0] * 6 #Creamos una lista vacía.
    i = 0

    while (i < 6): #Rellenamos la lista con números aleatorios evitando que se repitan.

        numero_random = randint(1, 49) 

        if numero_random not in (numeros_aleatorios):

            numeros_aleatorios[i] = numero_random
            i = i + 1
    
    #Devolvemos la lista ordenada al programa principal.
    return sorted(numeros_aleatorios)


#Enunciado.
print("\n*Programa que simula la compra automática de participaciones para la lotería Primitiva.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        participaciones = 10 #Le damos un valor inicial fuera de los rangos para que entre en el bucle.

        while (participaciones < 0 or participaciones > 6):

            participaciones = int(input("\n¿Cuántas apuestas quiere jugar? (Introduzca un valor entre 1 y 6)\n"))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

if (participaciones == 0):

    #Terminamos el programa.
    os.system("PAUSE")

else:

    #Llamamos a la función.
    mostrar_apuestas(participaciones)