#Programa: Actividad3_33.py
"""
Propósito:
    Calcula la raíz cuadrada de un número n usando el método de Newton- Raphson. Para eso, es necesario calcular 
    dónde se pone a cero la función. f(x) = x^2 - n. A través de la generación de los términos de la sucesión dada.
    
    Comenzando con un valor x0 Cualquiera se generan los términos hasta que la diferencia entre dos consecutivos sea menor 
    que una precisión específica. El programa debe solicitar el número al que se calculará la raíz cuadrada y la precisión deseada.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 19/11/2021


#Importación de módulos.
import os
from scipy import optimize


#Creamos la función.
def f(x):
    
    return(x**2 - numero)

#Creamos la función.
def newton_raphson(error):

    #Realizamos las operaciones.
    raiz = optimize.newton(f, 0, rtol = error) #optimize.newton(f(x), x0/numero inicial, tolerancia/error)
    
    #Devolvemos el valor de la variable al programa principal
    return raiz


#Enunciado.
print("\n*Programa que calcula la raíz cuadrada de un número dado, y con un error máximo dado.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        numero = -1 #Le damos el valor -1 para que entre en el bucle.

        while (numero < 0):

            numero = float(input("\nIntroduzca el número para calcular su raíz (Tiene que ser un número positivo): "))
        
        error = -1 #Le damos el valor -1 para que entre en el bucle.

        while (error <= 0 or error > 1):

            error = float(input("Introduzca el error que quiere cometer (Tiene que ser un valor entre 0 y 1): "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función.
raiz = newton_raphson(error)

#Mostramos el resultado.
print("\nLa raíz cuadrada de",numero,"con un error de ",error,"es:",raiz)

#FIN.
os.system("PAUSE")