#Programa: Actividad3_32.py
"""
Propósito:
    En matemáticas, la regla de Ruffini facilita el cálculo rápido de la división de cualquier polinomio entre un binomio de 
    la forma (x±r). La regla de Ruffini también permite localizar las raíces de un polinomio y factorizarlo en los binomios de la forma 
    (x±r) (siendo r un número entero). Haga un programa que lea un polinomio de hasta el grado 10, lea otro polinomio de la 
    forma (x±r) y aplique el método descrito.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 19/11/2021


#Importación de módulos.
import os
import numpy as np


#Creamos la función.
def ruffini(polinomio_grado, polinomio_r):

    #Realizamos los cálculos.
    cociente, resto = np.polydiv(polinomio_grado, polinomio_r)

    #Devolvemos los valores al programa principal.
    return cociente, resto

#Enunciado.
print("\n*Programa que aplica el método de Ruffini.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        grado = 0

        while (grado < 1 or grado > 10):

            grado = int(input("\n¿Cuál es el grado del polinomio a estudiar?\n"))

        #Creamos la lista del polinomio.
        polinomio_grado = []
        i = grado

        while (i >= 0):

            print("\nIntroduzca el valor que acompaña a la x de grado",i)
            n = float(input())
            polinomio_grado.append(n)
            i = i - 1

        #Mostramos el polinomio introducido.
        print("Has introducido el polinomio (desde ( x ^",grado,") hasta el término independiente): ",polinomio_grado)

        #Solicitamos el segundo polinomio y creamos el segundo polinomio.
        polinomio_r = [1.0] #Le damos el valor 1 ya que será el valor que acompañe a la x en (x ± r).

        r = float(input("\n¿Cuál será el valor de r para (x ± r)?\n"))

        polinomio_r.append(r)

        #Mostramos el polinomio introducido.
        if (polinomio_r[1] > 0):

            print("Has introducido el polinomio: ( x +",polinomio_r[1],")")

        else:

            print("Has introducido el polinomio: ( x",polinomio_r[1],")")

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función.
cociente, resto = ruffini(polinomio_grado, polinomio_r)

#Mostramos los resultados.
print("\nEl resultado de la división es:",cociente,"y su resto es:",resto[0])

#FIN.
os.system("PAUSE")