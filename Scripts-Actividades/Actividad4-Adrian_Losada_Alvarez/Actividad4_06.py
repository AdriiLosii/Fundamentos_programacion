#Programa: Actividad4_05.py
"""
Propósito:
Cree un programa que le permita hacer más seguras las contraseñas proporcionadas por el usuario en un 
fichero de entrada, generando otro de salida donde cada línea dispondrá de la contraseña original y la 
contraseña cambiada de la siguiente manera:
a) Si la contraseña tiene una vocal, la cambiará de acuerdo con la siguiente tabla:
A o a = <
E o e = 3
I o i = 1
O o o = 0
U o u = 8
b) Si la contraseña contiene otro carácter no vocal, la cambiará por las posiciones de carácter n más adelante, 
siendo n un número aleatorio menor que 4
"""
#Autor: Adrián Losada Álvarez
#Fecha: 16/12/2021


#Importación de módulos.
import os
from random import randint

#Creamos la función.
def solicitar_password():

    #Solicitamos los datos.
    password = str(input("Escriba su contraseña: "))

    #Devolvemos la variable.
    return password

#Creamos la función.
def modificar_password(password):

    #Definimos las variables.
    nueva_password = []
    numeros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    abecedario = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    #Modificamos la contraseña carácter a carácter según el criterio.
    for i in range(len(password)):

        if (str.lower(password[i]) == "a"):

            nueva_password.append("<")

        elif (str.lower(password[i]) == "e"):

            nueva_password.append("3")

        elif (str.lower(password[i]) == "i"):

            nueva_password.append("1")

        elif (str.lower(password[i]) == "o"):

            nueva_password.append("0")

        elif (str.lower(password[i]) == "u"):

            nueva_password.append("8")

        elif (password[i] == " "):

            nueva_password.append(" ")

        elif (password[i] == ","):

            nueva_password.append(",")

        elif (password[i] == "."):

            nueva_password.append(".")

        elif (str(password[i]) in numeros):

            nueva_password.append(password[i])

        else:

            numero_aleatorio = randint(0, 3) #Numero aleatorio menor que 4.
            nueva_password.append(abecedario[abecedario.index(password[i]) + numero_aleatorio]) #Cambiamos la consonante.

    nueva_password = "".join(nueva_password)

    #Devolvemos la variable.
    return nueva_password


#Programa principal.

#Enunciado.
print("\n*Programa que modifica la contraseña introducida por una más segura.*\n")

fichero_password = open("password.txt", "w") #Abrimos el fichero.

#Llamamos a la función para solicitar datos.
password = solicitar_password()

#Llamamos a la función para modificar la contraseña.
nueva_password = modificar_password(password)

#Escribimos las contraseñas en el fichero.
fichero_password.write("Contraseña original: " + password + "\n")
fichero_password.write("Contraseña nueva: " + nueva_password)

fichero_password.close() #Cerramos el fichero.

#Mostramos el contenido del fichero.
fichero_password = open("password.txt", "r") #Abrimos el fichero en modo lectura.

print("Contenido del fichero: \n")
fichero_password.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_password.read())

fichero_password.close() #Cerramos el fichero.

#FIN.
os.system("PAUSE")