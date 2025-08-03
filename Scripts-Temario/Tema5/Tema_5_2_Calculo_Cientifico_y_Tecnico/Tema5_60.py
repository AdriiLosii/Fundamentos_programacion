# Ejercicio 60
# Escribir una función que reciba como parámetros una lista y un valor escalar
# La función devuelve cuántas veces se repite el valor en la lista

import numpy as np


def veces1(lista, valor):
    veces = np.extract(lista == valor, lista)
    return len(veces)


def veces2(lista, valor):
    condicion = np.where(lista == valor)
    return np.size(condicion)


def genera_lista():
    x = int(input("Determina la longitud de la primera lista: "))
    return np.random.randint(0, 10, x)

"""
# En esta solución se itera sobre la lista de valores directamente elemento toma el valor de cada uno de los elementos de la lista.
def veces1(lista, valor):
    # se inicializa el contador
    veces = 0
    for elemento in lista:
        # si el elemento actual es el valor que se contabiliza
        if elemento == valor:
            # se incrementa el contador
            veces = veces + 1
# se retorna el valor al acabar el bucle
    return veces

# En esta solución se itera sobre la lista de los índices válidos para el parámetro lista, para acceder al valor de cada elemento de la lista se usan los [] y el valor del índice.


def veces2(lista, valor):
    veces = 0
    for i in range(len(lista)):
        if lista[i] == valor:
            veces = veces + 1
    return veces

"""


# Pedimos los datos necesarios
lista = genera_lista()
print("la lista generada es", lista)
valor = int(input("Dame un número: "))

# Solución
print('Usando extract: ', veces1(lista, valor))
print('Usando where: ', veces2(lista, valor))
