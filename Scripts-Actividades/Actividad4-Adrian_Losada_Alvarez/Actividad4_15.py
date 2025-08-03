#Programa: Actividad4_15.py
"""
Propósito:
    Escribe un programa que pida al usuario un número entero positivo n y escriba en el archivo datos2.txt lo 
    siguiente: x, x^2, √x para = 0 ... n (una línea para cada x).

    a. Lee el archivo anterior y visualízalo en pantalla. (Lectura del archivo de texto en una sentencia gestionando 
    los errores con excepciones)
    
    b. Igual que el anterior, pero proporcionando el nombre del archivo en línea de comandos.
    
    c. Lectura del archivo de texto línea a línea utilizando iteración.
    
    d. Lee el archivo datos2.txt y guarda al final de este la suma y el producto de los tres números para cada 
    línea del original (es decir, dos valores en cada línea: x + x^2 + √x y x · x^2 · √x para x = 0 ... n)
"""
#Autor: Adrián Losada Álvarez
#Fecha: 21/12/2021


#Importación de módulos.
import os
from math import sqrt

#Creamos la función.
def apartado_a(n):

    nombre_fichero = "datos2"

    fichero_datos2 = open(nombre_fichero + ".txt", "w") #Abrimos el fichero.

    crear_vector(n, nombre_fichero) #Llamamos a la función para crear el vector.

    fichero_datos2.close() #Cerramos el fichero.

    #Mostramos el contenido del fichero.
    fichero_datos2 = open(nombre_fichero + ".txt", "r") #Abrimos el fichero en modo lectura.

    print("Contenido del fichero: \n")
    fichero_datos2.seek(0) #Posicionamos el cursor al principio del archivo.
    print(fichero_datos2.read())

    fichero_datos2.close() #Cerramos el fichero.

#Creamos la función.
def apartado_b(n):

    nombre_fichero = str(input("Introduzca el nombre del archivo: "))

    fichero_datos2 = open(nombre_fichero + ".txt", "w") #Abrimos el fichero.

    crear_vector(n, nombre_fichero) #Llamamos a la función para crear el vector.

    fichero_datos2.close() #Cerramos el fichero.

    #Mostramos el contenido del fichero.
    fichero_datos2 = open(nombre_fichero + ".txt", "r") #Abrimos el fichero en modo lectura.
    
    print("Contenido del fichero: \n")
    fichero_datos2.seek(0) #Posicionamos el cursor al principio del archivo.
    print(fichero_datos2.read())

    fichero_datos2.close() #Cerramos el fichero.

#Creamos la función.
def apartado_c(n):
    
    nombre_fichero = "datos2"

    fichero_datos2 = open(nombre_fichero + ".txt", "r") #Abrimos el fichero en modo lectura.

    crear_vector(n, nombre_fichero) #Llamamos a la función para crear el vector.

    print("Contenido del fichero: \n")
    for linea in fichero_datos2:

        print(linea)

    fichero_datos2.close() #Cerramos el fichero.

#Creamos la función.
def apartado_d(n):
    
    nombre_fichero = "datos2"

    fichero_datos2 = open(nombre_fichero + ".txt", "a") #Abrimos el fichero en modo agregación.

    crear_vector(n, nombre_fichero) #Llamamos a la función para crear el vector.

    print("Contenido del fichero: \n")
    #Añadimos la suma y el producto al final del fichero.
    for i in range(n + 1):

        x = i
        cuadrado = i**2
        raiz = sqrt(i)
        suma = round(x + cuadrado + raiz, 3)
        producto = round(x * cuadrado * raiz, 3)

        fichero_datos2.write("x = " + str(x) + "    Suma = " + str(suma) + "    Producto = " + str(producto) + "\n")

    fichero_datos2.close() #Cerramos el fichero.

    #Mostramos el contenido del fichero.
    fichero_datos2 = open(nombre_fichero + ".txt", "r") #Abrimos el fichero en modo lectura.

    fichero_datos2.seek(0) #Posicionamos el cursor al principio del archivo.
    print(fichero_datos2.read())

    fichero_datos2.close() #Cerramos el fichero.

#Creamos la función.
def crear_vector(n, nombre_fichero):

    fichero_datos2 = open(nombre_fichero + ".txt", "w") #Abrimos el fichero.

    #Realizamos las operaciones.
    for i in range(n + 1):

        x = i
        cuadrado = i**2
        raiz = round(sqrt(i), 3)

        #Escribimos los resultados en el fichero.
        fichero_datos2.write("x = " + str(x) + "    x^2 = " + str(cuadrado) + "    Raiz cuadrada = " + str(raiz) + "\n")

    fichero_datos2.close() #Cerramos el fichero.


#Programa principal.

#Enunciado.
print("\n*Programa que pide un número entero positivo y realiza diversas operaciones.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        n = -1

        #Petición de datos.
        while (n < 0):

            n = int(input("Introduzca el número positivo: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Creamos el menú.
print("\n¿Qué opción quiere que se muestre?")
print("a) Visualizar el archivo datos2.")
print("b) Renombrar archivo y visualizar.")
print("c) Visualizar archivo datos2 linea a linea.")
print("d) Añadir suma y producto al archivo datos2.")
opcion = str(input())

if (str.lower(opcion) == "a"):

    apartado_a(n)

if (str.lower(opcion) == "b"):

    apartado_b(n)

if (str.lower(opcion) == "c"):

    apartado_c(n)

if (str.lower(opcion) == "d"):

    apartado_d(n)

#FIN.
os.system("PAUSE")