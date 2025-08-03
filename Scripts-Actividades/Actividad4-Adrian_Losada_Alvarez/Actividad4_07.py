#Programa: Actividad4_07.py
"""
Propósito:
    Existen métodos simples de cifrado para escribir mensajes secretos, por ejemplo, si usamos la "clave 
    murcielago", donde a las letras " murcielago " se les asignan los números 0,1,2,3,4,5,6,7,8 y 9 respectivamente. 
    Así, la palabra " hola " se transformará en " h967 ". Haga un programa PYTHON que cifre un fichero utilizando 
    dicho método.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 16/12/2021

#Creamos la función.
def pide_lineas():

    #Creamos una lista vacía.
    texto = []

    #Solicitamos los datos.
    print("Escriba su texto: (Pulse ENTER dos veces seguidas para finalizar)")

    fichero_encriptado.write("Texto introducido:\n")
    
    #Creamos un bucle infinito.
    while True:

        linea = input() #Guardamos la línea introducida en una variable.

        if linea: #Si lo introducido contiene algo.
            
            fichero_encriptado.write(linea + "\n") #Escribimos en el fichero el texto introducido.
            texto.append(encriptar_texto(linea)) #Llamamos a la función para modificar la cadena y rellenamos la lista.

        else: #Si lo introducido no contiene nada.

            break

    texto = "\n".join(texto) #Separamos la lista con separador salto de línea para formar el texto.
    fichero_encriptado.write("\nTexto encriptado: " + "\n" + texto) #Escribimos el texto en el fichero.

#Creamos la función.
def encriptar_texto(linea):

    #Creamos un variable vacía.
    nueva_linea = ''

    #Recorremos la linea carácter a carácter.
    for i in range(len(linea)):

        if (str.lower(linea[i]) == "m"):

            nueva_linea = nueva_linea + "0"

        elif (str.lower(linea[i]) == "u"):

            nueva_linea = nueva_linea + "1"

        elif (str.lower(linea[i]) == "r"):

            nueva_linea = nueva_linea + "2"

        elif (str.lower(linea[i]) == "c"):

            nueva_linea = nueva_linea + "3"

        elif (str.lower(linea[i]) == "i"):

            nueva_linea = nueva_linea + "4"

        elif (str.lower(linea[i]) == "e"):

            nueva_linea = nueva_linea + "5"

        elif (str.lower(linea[i]) == "l"):

            nueva_linea = nueva_linea + "6"

        elif (str.lower(linea[i]) == "a"):

            nueva_linea = nueva_linea + "7"

        elif (str.lower(linea[i]) == "g"):

            nueva_linea = nueva_linea + "8"

        elif (str.lower(linea[i]) == "o"):

            nueva_linea = nueva_linea + "9"

        else: #Si el carácter es uno distinto a los contenidos en "murcielago".

            nueva_linea = nueva_linea + linea[i]

    #Devolvemos la variable.
    return nueva_linea


#Importación de módulos.
import os

#Programa principal.

#Enunciado.
print("\n*Programa que encripta el texto dado según el criterio.*\n")

fichero_encriptado = open("encriptado.txt", "w") #Abrimos el fichero.

#Llamamos a la función para solicitar el texto.
pide_lineas()

fichero_encriptado.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_encriptado = open("encriptado.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_encriptado.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_encriptado.read())

fichero_encriptado.close() #Cerramos el fichero.

#FIN.
os.system("PAUSE")