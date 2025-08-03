# Ejercicio 61
# Escribir una función que reciba como parámetros una lista y un valor escalar
# La función devuelve la posición del valor en la lista
import numpy as np


def Posicion(valor, lista):
    indice = np.where(lista == valor)
    if valor in lista:
        return np.amin(indice, axis=None)
    else:
        return None


def genera_lista():
    x = int(input("Determina la longitud de la primera lista: "))
    return np.random.randint(0, 10, x)

"""
# En este caso es más conveniente recorrer la lista usando índices porque se necesita saber en donde esta el valor buscado.
def donde_esta(lista, valor):

    # ya que Python dispone del operador in, nos permite devolver None directamente si valor no esta en lista, sin tener que recorrerla de forma explícita.
    # Si el valor esta en la lista:
    if valor in lista:
        # recorremos la lista
        for i in range(len(lista)):
            # si se encuentra el valor
            if lista[i] == valor:
                # se retorna su indice
                return i
# en caso contrario se retorna None
    else:
        return None

"""



# Pedimos los datos necesarios
lista = genera_lista()
print("la lista generada es", lista)
valor = int(input("Dame un número: "))

print("La posición que ocupa es", Posicion(valor, lista))
