#Programa: Actividad4_03.py
"""
Propósito:
    Cree una función que reciba un fichero de cadenas de caracteres que contenga frases, en cualquier formato, 
    y devuelva otro fichero con las mismas frases, pero cambiando la primera letra de cada palabra a mayúscula, sí 
    es minúscula, a minúscula si es mayúscula, y no hará nada si es un dígito. El resto de los caracteres del fichero los 
    devolverá en minúsculas. Esto sólo lo hará para aquellas palabras que ocupen un lugar impar en la frase, o que 
    tengan un número impar de letras.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 13/12/2021


#Importación de módulos.
import os

#Creamos la función.
def pide_lineas():

    #Creamos una lista vacía.
    texto = []

    #Solicitamos los datos.
    print("Escriba su texto: (Pulse ENTER dos veces seguidas para finalizar)")
    
    #Creamos un bucle infinito.
    while True:

        linea = input() #Guardamos la línea introducida en una variable.
        linea = linea.split() #Creamos una lista con la cadena introducida.

        if linea: #Si lo introducido contiene algo.
            
            linea = alternar_mayusculas_minusculas(linea) #Llamamos a la función para modificar la cadena.
            linea = " ".join(linea) #Separamos la lista con separador espacio en blanco para formar la frase.
            texto.append(linea) #Rellenamos la lista.

        else: #Si lo introducido no contiene nada.

            break #Salimos del bucle.

    texto = "\n".join(texto) #Separamos la lista con separador salto de línea para formar el texto.
    fichero_frase.write(texto) #Escribimos el texto en el fichero.

#Creamos la función.
def alternar_mayusculas_minusculas(linea):

    #Creamos una lista vacía.
    nueva_linea = []

    #Realizamos las operaciones.
    for palabra in linea:

        nueva_palabra = '' #Creamos un caracter "vacío".

        if (((linea.index(palabra) + 1) % 2) != 0): #Si la posición de la palabra es impar.
        
            for i in range(len(palabra)):

                letra = palabra[i]

                if i == 0: #Si es la primera letra de la palabra.

                    nueva_palabra = nueva_palabra + letra.swapcase()

                else: #Si es otra letra.

                    nueva_palabra = nueva_palabra + letra.lower()

            nueva_linea.append(nueva_palabra) #Añadimos la nueva palabra a la línea.

        elif (len(palabra) % 2 != 0): #Si el número de caracteres de la palabra es impar.

            for i in range(len(palabra)):

                letra = palabra[i]

                if i == 0: #Si es la primera letra de la palabra.

                    nueva_palabra = nueva_palabra + letra.swapcase()

                else: #Si es otra letra.

                    nueva_palabra = nueva_palabra + letra.lower()

            nueva_linea.append(nueva_palabra) #Añadimos la nueva palabra a la línea.
        
        else: #Si no cumple ninguna condición.

            for i in range(len(palabra)):

                letra = palabra[i]

                nueva_palabra = nueva_palabra + letra.lower()
            
            nueva_linea.append(nueva_palabra) #Añadimos la nueva palabra a la línea.

    #Devolvemos la variable.
    return nueva_linea


#Programa principal.

#Enunciado.
print("\n*Programa que modifica una cadena según el criterio escrito.*\n")

fichero_frase = open("modificar_cadena.txt", "w") #Abrimos el fichero.

#Llamamos a la función para solicitar el texto.
pide_lineas()

fichero_frase.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_frase = open("modificar_cadena.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_frase.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_frase.read())

fichero_frase.close()

#FIN.
os.system("PAUSE")