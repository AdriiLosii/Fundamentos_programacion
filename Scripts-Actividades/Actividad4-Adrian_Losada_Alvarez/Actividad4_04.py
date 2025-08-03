#Programa: Actividad4_04.py
"""
Propósito:
    Cree una función que reciba un fichero de cadenas de caracteres que contenga frases, en cualquier formato, 
    y devuelva otro fichero con las mismas frases, pero con CADA una de las palabras escrita al revés. Por ejemplo, 
    sí recibe "Los niños jugaban la pelota" devolverá "soL soñin nabaguj a al atolep"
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
            
            linea = girar_palabras(linea) #Llamamos a la función para modificar la cadena.
            linea = " ".join(linea) #Separamos la lista con separador espacio en blanco para formar la frase.
            texto.append(linea) #Rellenamos la lista.

        else: #Si lo introducido no contiene nada.

            break

    texto = "\n".join(texto) #Separamos la lista con separador salto de línea para formar el texto.
    fichero_girar_palabras.write(texto) #Escribimos el texto en el fichero.

#Creamos la función.
def girar_palabras(linea):

    #Creamos una lista vacía.
    nueva_linea = []

    #Realizamos las operaciones.
    for palabra in linea:

        nueva_palabra = '' #Creamos un carácter "vacío".
        nueva_palabra = palabra[::-1] #Giramos la palabra.
        nueva_linea.append(nueva_palabra) #Rellenamos la lista.
    
    #Devolvemos la variable.
    return nueva_linea


#Programa principal.

#Enunciado.
print("\n*Programa que escribe las palabras del texto introducido al revés.*\n")

fichero_girar_palabras = open("girar_palabras.txt", "w") #Abrimos el fichero.

#Llamamos a la función para solicitar el texto.
pide_lineas()

fichero_girar_palabras.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_girar_palabras = open("girar_palabras.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_girar_palabras.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_girar_palabras.read())

fichero_girar_palabras.close() #Cerramos el fichero.

#FIN.
os.system("PAUSE")