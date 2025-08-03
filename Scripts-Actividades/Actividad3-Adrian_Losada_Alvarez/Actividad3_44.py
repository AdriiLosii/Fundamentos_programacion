#Programa: Actividad3_44.py
#Propósito: Representa gráficamente y = x^2 * e^(-x/10) * sen(10x) con 0 ≤ x ≤ 10, red (Grid), y títulos de ejes Velocidad (m/s) y Aceleración (m/s2).
#Autor: Adrián Losada Álvarez
#Fecha: 21/11/2021


#Importación de módulos.
import os
from numpy import arange, e, sin, pi
from pylab import *


#Creamos la función.
def crear_array():

    x = arange(0, 10, 0.001) #arange(inicio, fin, salto)
    
    return x

#Creamos la función.
def crear_funcion():

    y = x**2 * e**(-x/10) * sin(10*x)
    
    return y

#Llamamos a la función.
def mostrar_grafica(x, y):

    plot(x, y) #Creamos la curva.
    xlabel("Velocidad (m/s)") #Nombramos el eje OX.
    ylabel("Aceleración (m/s2)") #Nombramos el eje OY.
    grid() #Mostramos la rejilla.
    show() #Mostramos la grafica.


#Enunciado.
print("\n*Programa que representa gráficamente: y = x^2 * e^(-x/10) * sen(10x) *\n")

#Llamamos a la función y asignamos el valor a la variable.
x = crear_array()

#Llamamos a la función y asignamos el valor a la variable.
y = crear_funcion()

#Llamamos a la función para mostrar la gráfica.
mostrar_grafica(x, y)

#FIN.
os.system("PAUSE")