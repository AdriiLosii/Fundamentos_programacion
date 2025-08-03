#Programa: Actividad3_47.py
"""
Propósito:
    Interpolación de funciones: dados m puntos {(xj, yj), j = 1 . . .m} de una función f(x) desconocida, se quiere calcular
    yi = f(xi) con xi != xj, j = 1 ... m. Los valores yi se denominan valores interpolados. Realiza un programa que a 
    partir de la función f(x) = seno(x) en 10 valores equidistantes en el intervalo [0, 2π], calcule los valores 
    interpolados en 50 valores equidistantes en el mismo intervalo. Utiliza interpolación lineal y cubica.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 23/11/2021


#Importación de módulos.
import os
from pylab import *
from scipy.interpolate import *


#Creamos la funcion.
def interpolacion():

    #Creamos las funciones.
    x = linspace(0, 2*pi, 10)
    y = sin(x)
    x_interp = linspace(0, 2*pi, 50)

    #Definimos el tamaño de la ventana emergente.
    figure(figsize=(12, 6)) #figsize(alto, ancho)

    #Creamos la curva con interpolación lineal.
    subplot(1, 2, 1) #Creamos multigráficos (columnas, filas, grafica a trabajar).
    plot(x, y, 'ob', label = 'Ptos. reales')
    y_interp_lineal = interp(x_interp, x, y)
    plot(x_interp, y_interp_lineal, 'g.-', label = 'Interp. lineal')
    #Añadimos título a la gráfica, nombramos los ejes y ponemos red.
    legend(loc = 'upper right')
    title('seno(x), interpolación lineal')
    xlabel('Eje X')
    ylabel('Eje Y')
    grid()

    #Creamos la curva con interpolación cúbica.
    subplot(1, 2, 2) #Creamos multigráficos (columnas, filas, grafica a trabajar).
    plot(x, y, 'ob', label = 'Ptos. reales')
    f = interp1d(x, y, 'cubic')
    y_interp_cubica = f(x_interp)
    plot(x_interp, y_interp_cubica, 'r.-', label = 'Interp. cúbica')
    #Añadimos título a la gráfica, nombramos los ejes y ponemos red.
    legend(loc = 'upper right')
    title('seno(x), interpolación cúbica')
    xlabel('Eje X')
    ylabel('Eje Y')
    grid()

    show() #Mostramos las gráficas.


#Enunciado.
print("\n*Interpolación de funciones.*\n")

#Llamamos a la función.
interpolacion()

#FIN.
os.system("PAUSE")