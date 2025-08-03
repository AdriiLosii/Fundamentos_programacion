#Programa: Actividad3_45.py
#Propósito: Representa la curva en forma paramétrica x(t) = t * cos(10*t), y(t) = t**2 * sin(10*t), con t = 0, …, 10 y con 1000 puntos.
#Autor: Adrián Losada Álvarez
#Fecha: 21/11/2021


#Importación de módulos.
import os
from numpy import cos, sin, pi
from pylab import *


#Creamos la función.
def crear_array():

    t = linspace(0, 10, 1000) #linspace(inicio, fin, cantidad de saltos)
    
    return t

#Creamos la función.
def crear_x():

    x = t * cos(10*t)
    
    return x

#Creamos la función.
def crear_y():

    y = t**2 * sin(10*t)
    
    return y

#Llamamos a la función.
def mostrar_grafica(t, x, y):

    plot(t, x, t, y) #Creamos la curva.
    xlabel("Eje X") #Nombramos el eje OX.
    ylabel("Eje Y") #Nombramos el eje OY.
    legend(('Funcion x(t)','Funcion y(t)'), prop = {'size':10},loc='upper right')
    grid() #Mostramos la rejilla.
    show() #Mostramos la grafica.


#Enunciado.
print("\n*Programa que representa gráficamente las curvas paramétricas: x(t) = t * cos(10*t), y(t) = t*2 * sin(10*t) *\n")

#Llamamos a la función y asignamos el valor a la variable.
t = crear_array()

#Llamamos a la función y asignamos el valor a la variable.
x = crear_x()

#Llamamos a la función y asignamos el valor a la variable.
y = crear_y()

#Llamamos a la función para mostrar la gráfica.
mostrar_grafica(t, x, y)

#FIN.
os.system("PAUSE")