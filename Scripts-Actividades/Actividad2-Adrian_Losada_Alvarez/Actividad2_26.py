#Programa: Actividad2_26.py
"""
Propósito:
Un número es divisible entre 7 cuando la diferencia entre dicho número sin la cifra de las unidades y el doble de la cifra 
de las unidades es 0 o múltiplo de 7 (la diferencia tiene que ser un número de dos dígitos). Hacer un programa que nos 
diga si un numero natural es múltiplo de 7, aplicando dicho método.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 24/10/2021


#Importación de módulos.
import os

#Creamos nuestra función.
def contar_digitos(numero):

    #Realizamos los cálculos.
    digitos_numero = numero
    digitos = 0

    while (digitos_numero != 0):

        digitos_numero = digitos_numero // 10
        digitos = digitos + 1
    
    #Devolvemos el valor de la variable al programa.
    return (digitos)

#Creamos nuestra función.
def multiplo_7(numero):

    #Realizamos los cálculos.
    numero_sin_unidad = numero // 10
    unidad_numero = numero % 10

    #Calculamos el posible múltiplo de 7.
    posible_multiplo = numero_sin_unidad - (2 * unidad_numero)

    #Comprobamos si es múltiplo de 7 o no.
    if ((posible_multiplo % 7) == 0):

        #Devolvemos la respuesta al programa.
        return True

#Enunciado.
print("\n*Programa que indica si el número dado es múltiplo de 7 o no.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        numero = int(input("¿Qué número quiere comprobar?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

if (numero < 0):

    print("\nError, introduzca un número positivo.\n")

else:

    (digitos) = contar_digitos(numero)

    if (digitos >= 3):

        if (multiplo_7(numero) == True):

            print("El número",numero,"es múltiplo de 7.\n")

        else:

            print("El número",numero,"NO es múltiplo de 7.\n")

    else:

        print("\nPor favor, introduzca número de 3 o más cifras.\n")

#FIN.
os.system("PAUSE")