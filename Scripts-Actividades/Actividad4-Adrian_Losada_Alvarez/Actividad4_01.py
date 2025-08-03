#Programa: Actividad4_01.py
"""
Propósito:
    Implemente un programa en PYTHON para asignar pesos a las frases leídas de un fichero. El peso de cada 
    frase será la suma del peso de sus letras. Los pesos de cada letra se calcularán con la regla de que 'A' lo 'a' se le 
    asignará un 1, una 'B' o 'b', un 2, y así sucesivamente hasta la 'Z' o 'z' que se le asigna 26. NO se considerará 'Ñ' ni
    'ñ. El programa generará un fichero de salida con cada frase y el peso de esta en cada línea.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 12/12/2021


#Importación de módulos.
import os

#Creamos la función.
def pide_lineas():

    #Solicitamos los datos.
    print("Escriba su texto: (Pulse ENTER dos veces seguidas para finalizar)")
    
    #Creamos un bucle infinito.
    while True:

        linea = input() #Guardamos la línea introducida en una variable.
        fichero_peso.write(linea) #Escribimos la línea introducida en el fichero.
        
        if linea: #Si lo introducido contiene algo.

            #Llamamos a la función para calcular el peso de la linea escrita.
            calcular_peso(str.lower(linea.strip()))
        
        else: #Si lo introducido no contiene nada.

            break #Salimos del bucle.

#Creamos la función.
def calcular_peso(linea):

    #Realizamos las operaciones.
    peso = 0
    letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    for i in linea: #Recorremos la cadena caracter a caracter.
        
        if i in letras:

            peso = peso + (letras.index(i) + 1) #Asignamos el peso de la letra según el orden de la lista y se lo sumamos el peso previo.

    #Cuando termine la línea:
    fichero_peso.write("    Peso = " + str(peso) + "\n") #Escribimos el peso en el fichero.
    peso = 0 #Reiniciamos el valor del peso.


#Programa principal.

#Enunciado.
print("\n*Programa que calcula el peso de la cadena introducida (No se considerará 'Ñ' o 'ñ').*\n")

fichero_peso = open("peso.txt", "w") #Abrimos el fichero.

#Llamamos a la función para solicitar el texto.
pide_lineas()

fichero_peso.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_peso = open("peso.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_peso.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_peso.read())

fichero_peso.close() #Cerramos el fichero.

#FIN.
os.system("PAUSE")