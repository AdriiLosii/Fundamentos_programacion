#Programa: Xullo_01.py
"""
Propósito:
    1. Define una matriz A con los datos 2 7 3 4 5 9 12.3 4 2 6 7 4 2 1 repartidos en 
    2 filas y calcula el valor máximo y mínimo de A, visualizándolos por pantalla.

    2. Crea dos vectores X e Y con la primera y segunda fila de A respectivamente. 
    Sea N la longitud de X e Y

        a. Calcula el producto escalar P de X e Y dado por la expresión:

        b. Calcula una matriz cuadrada B de orden N, donde P y cada elemento 
        Bij , con i, j = 0, . . . , N-1 viene dado por la expresión:

    Visualiza en la pantalla P y B.

    3. Recorre la matriz B por filas sumando sus elementos hasta que la suma sea 
    superior a P. Visualiza en la pantalla la suma, la fila y columna de la matriz 
    en la que se cumple la condición.

    4. Calcula el determinante de la matriz B y visualízalo por pantalla.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 06/01/2022


#Importación de módulos.
import os

#Creamos la matriz.
def definir_matriz():

    A = [(2, 7, 3, 4, 5, 9, 12.3), (4, 2, 6, 7, 4, 2, 1)]

    #Devolvemos la variable al programa principal.
    return A

#Creamos la función.
def maximos_y_minimos(A):

    #Calculamos el máximo.
    if (max(A[0]) > max(A[1])):

        maximo = max(A[0])
    
    else:

        maximo = max(A[1])

    #Calculamos el mínimo.
    if (min(A[0]) < min(A[1])):

        minimo = min(A[0])

    else:

        minimo = min(A[1])

    #Mostramos las respuestas.
    print("El máximo de A es:",maximo)
    print("El mínimo de A es:",minimo)

#Creamos la función.
def crear_vectores_XY(A):

    #Creamos los vectores.
    X = A[0]
    Y = A[1]

    #Devolvemos la variable al programa principal.
    return X, Y

#Creamos la función.
def producto_escalar(X, Y):

    P = 0
    N = len(X)

    #Calculamos el valor del producto escalar.
    for i in range(N - 1):

        P = P + X[i] * Y[i]

    #Devolvemos la variable al programa principal.
    return P

#Creamos la función.
def matriz_cuadrada(X, Y):

    B = [(), ()]
    N = len(X)

    #Calculamos la matriz cuadrada B.
    for i in range(N - 1):
        for j in range(N - 1):

            B[i][j] = X[i] * Y[j]

    #Devolvemos la variable al programa principal.
    return B


#Enunciado.
print("\n*Programa que realiza múltiples operaciones.*\n")

A = definir_matriz() #Llamamos a la función para crear la matriz.

maximos_y_minimos(A) #Llamamos a la función para calcular los valores máximos y mínimos de A.

X, Y = crear_vectores_XY(A) #Llamamos a la función para crear los vectores X e Y.

P = producto_escalar(X, Y) #Llamamos a la función para calcular el producto escalar.

B = matriz_cuadrada(X, Y) #Llamamos a la función para calcular la matriz cuadrada B.

#Mostramos los resultados.
print("Producto escalar:",P)
print("Matriz B:",B)

#FIN.
os.system("PAUSE")