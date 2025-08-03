#Programa: Actividad3_13.py
"""
Propósito:
    Implemente un programa para asignar pesos a las palabras o frases leídas por el teclado (hasta que el usuario decida).
    El peso de cada palabra o frase será la suma del peso de sus letras. Los pesos de cada letra se calcularán con la regla de que 
    'A' o 'a' asignarán un 1, una 'B' o 'b' a un 2, y así sucesivamente hasta que la 'Z' o la 'z' que asignó a 26. No se considerará 'Ñ' o 'ñ’.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/11/2021


#Importación de módulos.
import os

#Creamos la función.
def calcular_peso(cadena):

    #Realizamos los operaciones.
    peso = 0
    letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    for i in cadena: #Recorremos la cadena caracter a caracter.
        
        if i in letras:

            peso = peso + (letras.index(i) + 1) #Asignamos el peso de la letra según el orden de la lista y se lo sumamos el peso previo.
        
    #Devolvemos el valor al programa principal.
    return peso


#Enunciado.
print("\n*Programa que calcula el peso de la cadena introducida (No se considerará 'Ñ' o 'ñ').*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        cadena = str.lower(input("Introduzca la cadena a estudiar: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función para calcular el peso de la cadena.
print("\nEl peso de la cadena introducida es:",calcular_peso(cadena),"\n") #Mostramos el resultado.

#FIN.
os.system("PAUSE")