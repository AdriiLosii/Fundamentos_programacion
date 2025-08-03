#Programa: Actividad3_50.py
"""
Propósito:
    Curvas en escala logarítmica. Representa gráficamente las curvas: 
        1) f(x) = e**(-t/50) con escala Y logarítmica;
        2) f(x) = sin(2*pi*t) con escala X logarítmica;
        3) f(x) = 20 * e**(-t/10) con escalas X e Y logarítmicas.
    Usa t desde 0.01 hasta 20 con paso 0.01.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 25/11/2021


#Importación de módulos.
import os
from numpy import e, sin, pi
from pylab import *


#Creamos la función.
def mostrar_graficas():

    #Ajustamos la separación de las gráficas.
    subplots_adjust(hspace = 0.7)

    #Creamos el rango de la variable t.
    t = arange(0.01, 20, 0.01)

    #Creamos la primera curva.
    subplot(311)
    semilogy(t, e**(-t/50))
    title('Escala Y logarítmica.')
    grid()
    
    #Creamos la segunda curva.
    subplot(312)
    semilogx(t, sin(2*pi*t))
    title('Escala X logarítmica.')
    grid()
    
    #Creamos la tercera curva.
    subplot(313)
    loglog(t, (20 * e**(-t/10)))
    title('Escalas X e Y logarítmicas.')
    grid()

    show() #Mostramos las curvas.


#Enunciado.
print("\n*Programa que representa gráficamente curvas con escala logarítmica.*\n")

#Llamamos a la función.
mostrar_graficas()

#FIN.
os.system("PAUSE")