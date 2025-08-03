#Programa: Actividad2_03.py
#Propósito: Realizar un programa que calcule el cubo de los números.
#Autor: Adrián Losada Álvarez
#Fecha: 22/10/2021


#Importación de módulos.
import os

#Creamos la función.
def cubos (tope):

    #Definimos los valores iniciales.
    numero = 0
    impar = -1 #Le damos el valor -1 para que el cubo de 1 sea 1 y podamos ir de impar en impar.

    print("\nResultado: \n")

    #Realizamos los cálculos.
    while (numero != tope):

        cubos = 0 #Le damos el valor 0 para que se "reinicie" el valor de nuevo.
        numero = numero + 1

        while (cubos != numero ** 3): #Hasta que el valor de "cubos" no sea el mismo que el del propio número al cubo, el bucle no para.

            impar = impar + 2
            cubos = impar + cubos

        print("El cubo de",numero,"es:",cubos) #Mostramos el resultado.

#Enunciado.
print("\n*Programa que realiza el cubo de números.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        tope = int(input("¿Hasta que número quiere hacer cubos?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.
    
#Comprobamos los datos introducidos.
if (tope <= 0):

    print("Error, introduzca números mayores que 0.\n") #Mostramos el error.

else: #Si son correctos.

    #Llamamos a la función.
    cubos(tope)

#FIN.
os.system("PAUSE")