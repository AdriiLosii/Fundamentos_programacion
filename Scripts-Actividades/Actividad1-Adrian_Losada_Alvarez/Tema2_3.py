#Programa: Tema2_3.py
#Propósito: Escriba el programa en Python que calcule el volumen de una esfera.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula el volumen de una esfera.\n")

#Importamos la constante pi del módulo math.
from math import pi

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición del valor del radio de la esfera.
        radio = float(input("¿Cuál es el valor del radio de la esfera?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.
    
    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t****************************************************")
        print("\t**Error, introduzca un valor válido para el radio.**") #Mostramos el error.
        print("\t****************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if radio < 0: #Miramos si el valor introducido para el radio es negativo.

    print("Por favor, introduzca un valor positivo para el radio.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculo del volumen de la esfera.
    volumen = (4 / 3) * pi * radio ** 3

    #Mostramos el resultado de la operación en pantalla.
    print("El volumen de la esfera es:",round(volumen,3),"unidades al cubo.")

#FIN