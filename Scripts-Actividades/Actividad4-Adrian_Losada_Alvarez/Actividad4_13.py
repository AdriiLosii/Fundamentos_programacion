#Programa: Actividad4_13.py
"""
Propósito:
    Escribe un programa en PYTHON que pida por teclado un número entero m mayor que 100 comprobando que 
    el número sea correcto y realice las siguientes operaciones:

    a. Calcule cuatro vectores X, Y, Z, V con el siguiente contenido:
        i. X contiene los números del intervalo [0, m], múltiplos de 3 que contienen la cifra 3
        ii. Y contiene los números NO múltiplos de 3 que contienen la cifra 3
        iii. Z contiene los números múltiplos de 3 que NO contienen la cifra 3
        iv. V contiene el resto de los números del intervalo [0, m].
    Puedes comprobar si i tiene la cifra 3 con str(i).count(’3’)>0.

    b. Calcula el número de veces que hay que sumar el vector X para que la suma sea mayor que la suma de los 
    elementos del vector V.

    c. Pide por teclado el nombre de un archivo. Define la función guardaVector(), con los argumentos 
    necesarios, que guarde cada vector en una línea al final del fichero introducido por teclado. Si en el proceso 
    de escritura no hay errores, devuelve un 1 y, en caso contrario, devuelve un 0. Llama a la función 
    guardaVector() cuatro veces para guardar el contenido de los vectores X, Y, Z y V.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 20/12/2021


#Importación de módulos.
import os

#Creamos la función.
def vector_X(m):

    #Creamos una lista vacía.
    vector_X = []

    for i in range(m + 1):
        
        if (i % 3 == 0): #Miramos si es múltiplo de 3.

            if (str(i).count('3')>0): #Miramos si el número contiene la cifra '3'.

                vector_X.append(i) #Añadimos el número al vector.
    
    #Devolvemos la variable.
    return vector_X

#Creamos la función.
def vector_Y(m):

    #Creamos una lista vacía.
    vector_Y = []

    for i in range(m + 1):
        
        if (i % 3 != 0): #Miramos si no es múltiplo de 3.

            if (str(i).count('3')>0): #Miramos si el número contiene la cifra '3'.

                vector_Y.append(i) #Añadimos el número al vector.

    #Devolvemos la variable.
    return vector_Y

#Creamos la función.
def vector_Z(m):

    #Creamos una lista vacía.
    vector_Z = []

    for i in range(m + 1):
        
        if (i % 3 == 0): #Miramos si es múltiplo de 3.

            if (str(i).count('3')>0): #Miramos si el número contiene la cifra '3'.

                pass #La función de "pass" dentro de un if es no hacer nada en el caso de que se cumpla la condición.
            
            else:

                vector_Z.append(i) #Añadimos el número al vector.

    #Devolvemos la variable.
    return vector_Z

#Creamos la función.
def vector_V(m):

    #Creamos una lista vacía.
    vector_V = []

    for i in range(m + 1):

        vector_V.append(i) #Añadimos el número al vector.

    #Devolvemos la variable.
    return vector_V

#Creamos la función.
def guardaVector(vector):

    #Escribimos el vector en el fichero.
    return fichero_vectores.write(str(vector) + "\n")

#Creamos la función.
def suma_vector(vector):

    sumatorio = 0

    for i in range(len(vector)):

        sumatorio = sumatorio + vector[i]

    #Devolvemos la variable.
    return sumatorio


#Programa principal.

#Enunciado.
print("\n*Programa que pide un número entero mayor que 100 y hace distintas operaciones.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        m = 0

        #Petición de datos.
        while (m <= 100):

            m = int(input("Introduzca el número entero mayor que 100: "))

        nombre_fichero = str(input("Introduzca el nombre del fichero: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

fichero_vectores = open(nombre_fichero + ".txt", "w") #Abrimos el fichero.

#Llamamos a las funciones para crear los vectores.
vector_X = vector_X(m)
vector_Y = vector_Y(m)
vector_Z = vector_Z(m)
vector_V = vector_V(m)

#Llamamos a las funciones para hacer las sumas.
suma_X = suma_vector(vector_X)
suma_V = suma_vector(vector_V)

#Calculamos las veces que hace falta sumar el sumatorio del vector X para superar el sumatorio del vector V.

auxiliar = suma_X #Creamos una variable auxiliar con el valor del sumatorio del vector X.
veces = 0

while (suma_X < suma_V):

    suma_X = suma_X + auxiliar
    veces = veces + 1

#Escribimos el valor en el fichero.
fichero_vectores.write("Veces que hace falta sumar el sumatorio del vector X al inicial para superar el sumatorio del vector V: " + str(veces) + "\n\n")

#Escribimos los vectores en el fichero.
fichero_vectores.write("Vectores: \n")

fichero_vectores.write("Vector X: ")
guardaVector(vector_X)

fichero_vectores.write("Vector Y: ")
guardaVector(vector_Y)

fichero_vectores.write("Vector Z: ")
guardaVector(vector_Z)

fichero_vectores.write("Vector V: ")
guardaVector(vector_V)

#Mostramos el contenido del fichero.
fichero_vectores = open(nombre_fichero + ".txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_vectores.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_vectores.read())

fichero_vectores.close() #Cerramos el fichero.

#FIN.
os.system("PAUSE")