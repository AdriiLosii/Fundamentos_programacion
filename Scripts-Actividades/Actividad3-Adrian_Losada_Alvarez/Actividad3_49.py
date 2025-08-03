#Programa: Actividad3_49.py
"""
Propósito:
    Suma de una serie. Escribe un programa que calcule el valor aproximado de la serie numérica infinita
    Para esto, debes sumar los términos 1/n**2 mientras que su valor sea mayor que 10**(-5). El programa debe representar gráficamente: 
        a) los valores de los sumandos frente a n;
        b) el valor de la suma en función de n.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 24/11/2021


#Importación de módulos.
import os
from pylab import *
from sympy import *


#Creamos la función.
def sumatorio():

    #Realizamos los cálculos.
    sumatorio = 0
    sumando = 1
    n = 1
    tope = 1e-5
    x = []
    y = []
    z = []
    
    while (sumando > tope):

        sumando = 1.0/n**2
        sumatorio = sumatorio + sumando

        #Creamos los vectores.
        x.append(n)
        y.append(sumando)
        z.append(sumatorio)

        n = n + 1

    #Devolvemos el valor de la variable al programa principal.
    return x, y, z, sumatorio

#Creamos la función.
def valor_exacto():

    n = symbols('n')

    #Realizamos los cálculos.
    v_exacto = Sum(1/n**2,(n,1,oo)).evalf()

    #Devolvemos el valor de la variable al programa principal.
    return v_exacto

#Creamos la función.
def graficas(x, y, z):

    #Ajustamos las gráficas.
    subplots_adjust(hspace = 0.5)

    #Creamos la primera curva.
    subplot(211)
    semilogy(x, y)
    title("Valores de los sumandos frente a n")
    grid()

    #Creamos la segunda curva.
    subplot(212)
    semilogy(x, z)
    title("Valor de la suma en función de n")
    grid()

    show() #Mostramos las curvas.


#Enunciado.
print("\n*Programa que representa gráficamente los valores de los sumandos frente a n y el valor de la suma en función de n del sumatorio (1 / n**2).*\n")

#Llamamos a la función y asignamos el valor a las variables.
x, y, z, resultado = sumatorio()

#Llamamos a la función y asignamos el valor a las variables.
v_exacto = valor_exacto()

#Mostramos los resultados.
print("El valor del sumatorio es:",resultado)
print("El valor exacto sería:",v_exacto)
print("Diferencia:",(abs(resultado - v_exacto)))

#Llamamos a la función para crear y mostrar las gráficas.
graficas(x, y, z)

#FIN.
os.system("PAUSE")