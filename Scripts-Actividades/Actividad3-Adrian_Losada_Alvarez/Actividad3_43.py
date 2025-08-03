#Programa: Actividad3_43.py
"""
Propósito:
    Escribir una función que devuelva True si el número que se pasa como parámetro es automórfico, False en caso 
    contrario. Un número es automórfico si aparece al final de su cuadrado. Por ejemplo, 25 al cuadrado es 625, luego 25 es 
    automórfico. Usando esa función escribir un programa que muestre los n primeros números automórficos. El número de 
    automórficos se pide por el teclado.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 21/11/2021


#Importación de módulos.
import os


#Creamos la función.
def automorficos (tope):

    #Realizamos los cálculos.
    contador = 0

    for i in range (tope + 1):

        cuadrado = str(i**2)
        numero = str(i)

        if (numero == cuadrado[-len(numero):]): #En esta linea comprobamos si el numero es igual a su cuadrado de derecha a izquierda.

            print(i, ' '*(10-len(numero)), i**2)
            contador = contador + 1


#Enunciado.
print("\n*Programa que muestra los números automórficos hasta un número dado.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        tope = int(input("\nIntroduzca el número hasta el que quiere que se muestren números automórficos: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función.
print("i",' '*9,"i**2")
automorficos(tope)


#FIN.
os.system("PAUSE")