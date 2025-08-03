#Programa: Actividad3_03.py
"""
Propósito:
    Implemente un programa con vectores que contengan números binarios de 32 bits, asumiendo que el bit más
    significativo está en la posición 0 y el menos significativo en 31. Se deben incluir procedimientos de conversión de entero a
    binario y viceversa, así como la suma y la resta de números binarios. Para hacer la resta, se deberá implementar el
    complemento a dos de un número binario.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 06/11/2021


#Importación de módulos.
import os
from math import floor

#Creamos la función.
def entero_a_binario (entero):

    #Realizamos los cálculos.
    binario = [0] * 32

    for i in range(31, -1, -1):

        binario[i] = floor(entero % 2)
        entero = entero / 2

    #Devolvemos el valor al programa principal.
    return binario

#Creamos la función.
def suma(binario1, binario2):

    #Realizamos los cálculos.
    suma = [0] * 32
    me_llevo = 0
    
    for i in range(31, -1, -1):

        suma[i] = floor((binario1[i] + binario2[i] + me_llevo) % 2)
        me_llevo = floor((binario1[i] + binario2[i] + me_llevo) // 2)
    
    #Devolvemos el valor al programa principal.
    return suma

#Creamos la función.
def complemento_a_2(binario2):

    #Realizamos los cálculos.
    complemento = [0] * 32
    i = 31

    #Copiamos el número original hasta encontrar el primer 1.
    while (binario2[i] != 1):

        complemento[i] = binario2[i]
        i = i - 1
    
    complemento[i] = binario2[i] #Una vez encontrado se lo asignamos al complemento a 2.

    #Escribimos el valor opuesto, si es 1 escribirá 0 y viceversa.
    for j in range(i-1, -1, -1):

        complemento[j] = (binario2[j] + 1) % 2

    #Devolvemos el valor al programa principal.
    return complemento

#Creamos la función.
def binario_a_entero (binario):

    #Realizamos los cálculos
    entero = 0
    potencia = 1

    for i in range (31, -1, -1):

        entero = entero + binario[i] * potencia
        potencia = potencia * 2

    #Devolvemos el valor al programa principal.
    return entero

#Enunciado.
print("\n*Programa que convierte un número entero a binario, y realiza la suma y resta de dichos números.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        entero1 = int(input("Introduzca el primer número entero: "))
        entero2 = int(input("Introduzca el segundo número entero: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Comprobamos que los datos introducidos sean correctos.
if (entero1 <= 0 or entero2 <= 0):

    print("Por favor, introduzca números mayores que 0.")

elif (entero1 < entero2):

    print("Error, el primer número debe ser mayor que el segundo.")

else:

    #Llamamos a la función y asignamos el valor a las variables.
    binario1 = entero_a_binario(entero1)
    binario2 = entero_a_binario(entero2)

    #Mostramos los números enteros convertidos a binarios.
    print("El primero número convertido a binario es: ",*binario1)
    print("El segundo número convertido a binario es: ",*binario2)


    #SUMA:
    #Llamamos a la función y asignamos el valor a las variables.
    suma_binario = suma(binario1, binario2)

    #Mostramos la suma de los números binarios.
    print("La suma, en número binario, de los números quedaría: ",*suma_binario)

    #Llamamos a la función y asignamos el valor a las variables.
    suma_entero = binario_a_entero(suma_binario)

    #Mostramos el valor en forma entera.
    print("Que en forma de entera sería: ",suma_entero)


    #RESTA:
    #Llamamos a la función y asignamos el valor a las variables.
    complemento = complemento_a_2(binario2)

    #Llamamos a la función y asignamos el valor a las variables.
    resta_binario = suma(binario1, complemento)

    #Mostramos la resta de los número binarios.
    print("La resta, en número binario, de los números quedaría: ",*resta_binario)

    #Llamamos a la función y asignamos el valor a las variables.
    resta_entero = binario_a_entero(resta_binario)

    #Mostramos el valor en forma entera.
    print("Que en forma entera sería: ",resta_entero)


#FIN.
os.system("PAUSE")