#Programa: Actividad2_14.py
#Propósito: Hacer un programa que nos dé todos los números enteros positivos de cuatro cifras que estén formados por dos cuadrados perfectos.
#Autor: Adrián Losada Álvarez
#Fecha: 25/10/2021


#Importación de módulos.
import os

#Creamos la función.
def doble_cuadrado_perfecto():

    for i in range(1, 32): #Creamos el rango hasta 32, ya que el anterior (31) al cuadrado da 961, es decir, es el último número al cuadrado de 3 cifras

        #Dividimos el rango anterior en 3 grupos para así conseguir todas las posibles combinaciones de cuadrados perfectos.
        if (i ** 2 < 10):

                for j in range(0, 32):

                    print(i * 1000 + (j ** 2)) #Mostramos el resultado.


        elif (i >= 4 and i < 10):
                
                for j in range(0,10):

                    print((i ** 2) * 100 + (j ** 2)) #Mostramos el resultado.

        else:

                for j in range(0, 10):

                    print((i ** 2) * 10 + j) #Mostramos el resultado.

#Enunciado.
print("\n*Programa que nos da todos los números enteros positivos de cuatro cifras formados por dos cuadrados perfectos.*\n")

#Llamamos a la función.
doble_cuadrado_perfecto()

#FIN.
os.system("PAUSE")