#Programa: Actividad2_19.py
"""
Propósito: 
Hacer una función que reciba un número real y lo normalice en punto flotante, es decir, nos dará un número real cuya 
parte entera sólo consta de un dígito entre 1 y 9 (que será la primera cifra significativa del valor a representar) el signo y el exponente.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 25/10/2021


#Importación de módulos.
import os

#Creamos la función.
def notacion_cientifica(numero):

    if (abs(numero) > 1):

        exponente = 0
        numero_cientifica = numero

        while (abs(numero_cientifica) >= 10):

            exponente = exponente + 1
            numero_cientifica = numero_cientifica / 10

    else:

        exponente = 0
        numero_cientifica = numero

        while (abs(numero_cientifica) < 1):

            exponente = exponente - 1
            numero_cientifica = numero_cientifica * 10

    return (numero_cientifica, exponente)

#Enunciado.
print("\n*Programa que pasa un número dado a notación científica.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        numero = float(input("\n¿Qué número desea pasar a notación científica.\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

#Llamamos a la función.
notacion_cientifica(numero)

#Asociamos los datos dados por la función.
(numero_cientifica, exponente) = notacion_cientifica(numero)

#Mostramos el resultado.
print("El número",numero,"en notación científica es:",numero_cientifica,"* 10 ^",exponente,"\n")

#FIN.
os.system("PAUSE")