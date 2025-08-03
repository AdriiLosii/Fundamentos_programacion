#Programa: Tema2_15.py
#Propósito: 
"""
Hacer un programa en Python para calcular la probabilidad en la distribución binomial de que al lanzar un dado n veces, 
se obtenga como resultado k veces el número 6, donde n es el número de tiradas del dado y k es el número de seises que se quieren obtener.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que calcula la probabilidad de que salga el número 6 las veces indicadas dado un número de tiradas.\n")

#Importamos factorial del módulo math.
from math import factorial

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        n = tiradas = float(input("¿Cuántas veces quiere tirar el dado?\n"))
        k = veces_sale_seis = float(input("¿Cuántas veces quiere que salga un 6?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if n <= 0: #Miramos si el valor introducido es negativo.

    print("Por favor, introduzca un valor positivo distinto de cero para las tiradas.") #Mostramos el mensaje.

elif k < 0: #Miramos si el valor introducido es negativo.

    print("Por favor, introduzca un valor positivo para las veces que sale el número seis.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculos.
    probabilidad = ((factorial(n) / (factorial(k) * factorial(n - k))) * ((1 / 6) ** k) * ((5 / 6) ** (n - k)))

    #Mostramos el resultado.
    print("La probabilidad de que toque el número 6",k,"vez/veces tirando el dado",n,"vez/veces es de:",round(probabilidad,3))

#FIN