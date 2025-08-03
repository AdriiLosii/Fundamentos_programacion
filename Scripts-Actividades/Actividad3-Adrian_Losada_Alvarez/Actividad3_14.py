#Programa: Actividad3_14.py
"""
Propósito:
    Cree una función que reciba una cadena de caracteres que contengan una frase, en cualquier formato, y devuelva la 
    misma frase, pero cambiando la primera letra de cada palabra a mayúscula, si es minúscula, a minúscula si es mayúscula, y no 
    hará nada si es un dígito. El resto de los caracteres de la frase los devolverán en minúsculas.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/11/2021


#Importación de módulos.
import os

#Creamos la función.
def alternar_mayusculas_minusculas(frase):

    #Realizamos las operaciones.
    nueva_frase = []

    for palabra in frase:

        nueva_palabra = '' #Creamos un caracter "vacío".

        for i in range(len(palabra)):

            letra = palabra[i]

            if i == 0: #Si es la primera letra de la palabra.

                nueva_palabra = nueva_palabra + letra.swapcase()

            else: #Si es otra letra.

                nueva_palabra = nueva_palabra + letra.lower()

        nueva_frase.append(nueva_palabra) #Añadimos la letra a la cadena hasta crear la nueva frase.
    
    #Devolvemos el valor de la variable al programa principal.
    return (nueva_frase)
        

#Enunciado.
print("\n*Programa que cambia la primera letra de cada palabra a minúscula si es mayúscula y viceversa, el resto de letras las devolverá en minúscula.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        cadena = str(input("Introduzca la frase a estudiar: "))
        cadena = cadena.split() #Creamos una lista con las palabras separadas por espacios.

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Llamamos a la función y asignamos el valor a la variable.
frase_modificada = alternar_mayusculas_minusculas(cadena)

#Mostramos el resultado.
print("La nueva frase quedaría: ",' '.join(frase_modificada),"\n")

#FIN.
os.system("PAUSE")