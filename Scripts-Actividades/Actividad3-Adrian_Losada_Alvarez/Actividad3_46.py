#Programa: Actividad3_46.py
#Propósito: Representa el vector xi = arctan((i**2 - 1) / (i**2 + 1)) con i = −10,−9, …, 10, y con barras de error de color rojo con alturas dadas por ei = sin(xi) / 10
#Autor: Adrián Losada Álvarez
#Fecha: 23/11/2021


#Importación de módulos.
import os
from numpy import arange, arctan, sin, pi
from pylab import *


#Creamos la función.
def crear_array():

    x = arange(-10, 11, 1) #arange(inicio, fin, salto)
    
    return x

#Creamos la función.
def crear_xi():

    xi = arctan( (i**2 - 1) / (i**2 + 1) )
    
    return xi

#Creamos la función.
def crear_error(xi):

    error = sin(xi) / 10
    
    return error

#Llamamos a la función.
def mostrar_grafica(i, xi, error):

    plot(i, xi, 'b') #Creamos la curva.
    errorbar(i, xi, yerr = error, ecolor = "r")
    xlabel("Eje X") #Nombramos el eje OX.
    ylabel("Eje Y") #Nombramos el eje OY.
    grid() #Mostramos la rejilla.
    show() #Mostramos la grafica.


#Enunciado.
print("\n*Programa que representa gráficamente la curva xi = arctan((i**2 - 1) / (i**2 + 1)) con i = −10,−9, …, 10, y con barras de error de color rojo con alturas dadas por ei = sin(xi / 10). *\n")

#Llamamos a la función y asignamos el valor a la variable.
i = crear_array()

#Llamamos a la función y asignamos el valor a la variable.
xi = crear_xi()

#Llamamos a la función y asignamos el valor a la variable.
error = crear_error(xi)

#Llamamos a la función para mostrar la gráfica.
mostrar_grafica(i, xi, error)

#FIN.
os.system("PAUSE")
