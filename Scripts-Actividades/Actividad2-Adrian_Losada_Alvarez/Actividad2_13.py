#Programa: Actividad2_13.py
#Propósito: Hacer un programa que nos de todos los números enteros positivos menores que 1000, que cumplan a condición de que a suma das cifras de su cubo, es un cuadrado perfecto.
#Autor: Adrián Losada Álvarez
#Fecha: 25/10/2021


#Importación de módulos.
import os
from math import sqrt

#Cramos la función.
def suma_cifras(n): #Esta función realizará la suma de las cifras del número al cubo.

    suma = 0

    while (n > 0):
        
        suma = suma + (n % 10)
        n = n // 10

    return (suma)

#Creamos la función.
def es_cuadrado_perfecto(n): #Esta función comprobará si el número a estudiar es un cuadrado perfecto o no.

    raiz = int(sqrt(n))

    return (n == (raiz ** 2))

#Enunciado.
print("\n*Programa que nos da todos los números enteros positivos menores que 1000, que cumplen la condición de que la suma de las cifras de su cubo, es un cuadrado perfecto.*\n")

print("Los números positivos con cuadrado perfecto menores que 1000 son:")
for i in range(1, 1000): #Definimos el rango de los números que se estudiarán.

    #Llamamos a las funciones.
    if es_cuadrado_perfecto(suma_cifras(i**3)):

        #Mostramos el restulado.
        print(i)

#FIN.
os.system("PAUSE")