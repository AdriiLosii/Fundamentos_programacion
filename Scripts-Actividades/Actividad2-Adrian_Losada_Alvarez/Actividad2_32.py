#Programa: Actividad2_32.py
#Propósito: Hacer un programa en el que dado un número N diferente de 1, escriba todos los enteros comprendidos entre 1 y N que sean múltiplos de 3 o de 7, pero no múltiplo de los dos a la vez.
#Autor: Adrián Losada Álvarez
#Fecha: 24/10/2021


#Importación de módulos.
import os

#Creamos la función.
def multiplos(tope):

    #Realizamos las comprobraciones.
    if ((n % 3) == 0):

        if ((n % 7) == 0):

            return False #Si es múltiplo de los dos.

        else:

            return True #Si es múltiplo de 3.

    else:

        if ((n % 7) == 0):

            if ((n % 3) == 0):

                return False #Si es múltiplo de los dos.

            else:

                return True #Si es múltiplo de 7.

        else:

            return False #Si no es múltiplo de ninguno.


#Enunciado.
print("\n*Programa que lee un número N y escribe los números comprendidos entre 1 y N que sean múltiplos de 3 o 7 pero no de los dos a la vez.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        tope = int(input("Hasta que número quiere que se muestren los múltiplos?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

if (abs(tope) >= 3):

    print("\nLos números múltiplos de 3 o 7 comprendidos entre 1 y",tope,"son:")

    if (tope > 0): #Si el número introducido es positivo.

        n = 3 #Iniciamos en 3 porque sabemos que ni 1 ni 2 son múltiplos de 3.

        while (n <= tope):

            if (multiplos(tope) == True):
                
                print(n) #Mostramos el resultado.
                
            n = n + 1 #Sumamos al número inicial 1 para acercarnos al tope.

    else:

        n = -3 #Iniciamos en -3 porque sabemos que ni -1 ni -2 son múltiplos de -3.

        while (n >= tope):

            if (multiplos(tope) == True):

                print(n)

            n = n - 1 #Restamos al número inicial 1 para acercarnos al tope.

else:

    print("\nNo hay múltiplos de 3 o 7 entre 1 y",tope,"\n")

#FIN.
os.system("PAUSE")