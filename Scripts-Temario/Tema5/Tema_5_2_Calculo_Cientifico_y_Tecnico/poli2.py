"""
Algortimo para la resolucion de operaciones entre 2 polinomios
Ejercicio: Resolver la siguiente multiplicación de polinomios
P(x) = 7*x**3 + 2*x**2 + x - 7
Q(x) = x**2 + 3
"""

#Importamos la libreria SympY para usar variables simbolicas (x, y)
import numpy as np
import sympy

#Obtenes los dos polinomios introducidos por el usuario
P1 = [7,2,1,-7]

P2 = [1,0,3]

print("\n")

#Definimos los simbolos
#sympy.init_printing()
x = sympy.symbols('x')

#Luego almacenamos en varibles los dos polinomios procesados por la funcion Poly de sympy
Poly1 = np.poly1d(P1)
Poly2 = np.poly1d(P2)

#Declaramos una funcion para cada operacion que querramos utilizar

def mult(p1, p2):
	return p1 * p2

def suma(p1, p2):
	return p1 + p2

def res(p1, p2):
	return p1 - p2

def div(p1, p2):
	return p1 / p2

#Guardamos los valores retornados por las funciones y les pasamos los 2 polinomios como parametros,  Poly1 y Poly2
resultMult = mult(Poly1, Poly2)
resultSuma = suma(Poly1, Poly2)
resultDiv = div(Poly1, Poly2)
resultRes = res(Poly1, Poly2)

#Mostramos el valor que deseemos
print("Resultado: \n", resultMult)
print("Resultado: \n", resultSuma)
print("Resultado: \n", resultDiv)
print("Resultado: \n", resultRes)