#Programa: Tema2_1.py
#Propósito: Escribir un programa Python que calcule la longitud de una circunferencia y el área del círculo correspondiente.
#Autor: Adrián Losada Álvarez
#Fecha: 15/09/2021

#Enunciado.
print("\nPrograma que calcula la longitud de una circunferencia y el área del círculo correspondiente.\n")

#Importamos la constante de pi del módulo math.
from math import pi

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición del valor del radio.
        radio = float(input("¿Cuál es el radio de la circunferencia?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t****************************************************")
        print("\t**Error, introduzca un valor válido para el radio.**") #Mostramos el error.
        print("\t****************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if radio < 0: #Miramos si el valor introducido para el radio es negativo.

    print("Por favor, introduzca un valor positivo para el radio.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculo de la longitud de la circunferencia.
    longitud = 2 * pi * radio

    #Cálculo del área del círculo.
    area = pi * radio ** 2

    #Mostramos los resultados con la unidad escogida.
    print("La longitud de la circunferencia es:",round(longitud,3),"unidades.")
    print("El área del círculo correspondiente es:",round(area,3),"unidades al cuadrado.")

#FIN