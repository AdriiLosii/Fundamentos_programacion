#Programa: Actividad3_48.py
#Propósito: Dados los puntos con coordenadas x= [0,1,2,3,4,5], y= [1,-0.6242,-1.4707,3.2406,-0.7366,-6.3717], ajústalos a un polinomio de orden 5 y representa gráficamente los puntos y el polinomio.
#Autor: Adrián Losada Álvarez
#Fecha: 24/11/2021


#Importación de módulos.
import os
from pylab import *


#Creamos la función.
def crear_polinomio_y_mostrar_gráfica():

    #Definimos los puntos en X e Y.
    x = linspace(0, 5, 6)
    y = [1, -0.6242, -1.4707, 3.2406, -0.7366, -6.3717]

    polinomio = polyfit(x, y, 5) #Creamos el polinomio de grado 5.

    #Creamos la gráfica.
    xp = linspace(min(x), max(x), 100)
    yp = polyval(polinomio, xp)
    plot(x, y, 'o-', xp, yp, '--',)
    legend(('Ptos. reales','Trayectoria'), prop = {'size':10},loc='upper right') #Definimos la posición de la leyenda.
    xlabel("Eje X") #Nombramos el eje OX.
    ylabel("Eje Y") #Nombramos el eje OY.
    grid()

    #Mostramos la gráfica.
    show()

    #Devolvemos la variable al programa principal.
    return polinomio


#Enunciado.
print("\n*Programa que representa gráficamente los puntos x= [0,1,2,3,4,5], y= [1,-0.6242,-1.4707,3.2406,-0.7366,-6.3717] y muestra el polinomio.*\n")

#Llamamos a la función para crear el polinomio y mostrar los puntos gráficamente.
print("El polinomio de grado 5 sería: ",crear_polinomio_y_mostrar_gráfica())

#FIN.
os.system("PAUSE")