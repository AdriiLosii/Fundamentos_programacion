#Programa: Actividad2_29.py
#Propósito: Necesitamos un programa para obtener la letra del NIF a partir del número del DNI.
#Autor: Adrián Losada Álvarez
#Fecha: 24/10/2021


#Importación de módulos.
import os

#Creamos nuestra función.
def leer_digitos(DNI):

    #Realizamos los cálculos.
    digitos_DNI = DNI
    digitos = 0

    while (digitos_DNI != 0):

        digitos_DNI = digitos_DNI // 10
        digitos = digitos + 1

    #Devolvemos la variable al programa.
    return (digitos)

def obtener_letra_NIF(DNI):

    #Realizamos los cálculos.
    resto_DNI = DNI % 23

    #Creamos una lista.
    #Las listas funcionan de la siguiente forma:
    #Se abren y se cierran respectivamente con [] 
    #Para diferenciar un elemento del siguiente se separan con comas.
    #Hay que tener en cuenta que en las listas el primer elemento no es el 1, sino el 0, es decir, a la "T" le corresponde el valor 0, a la "R" el 1, etc.
    letra_NIF = ["T", "R", "W", "A", "G", "M", "Y", "F", "P", "D", "X", "B", "N", "J", "Z", "S", "Q", "V", "H", "L", "C", "K", "E", "T"]

    #Según el resultado de la operación previa, obtenemos un número que está asignado a una letra de la lista anterior.
    letra_NIF = letra_NIF[resto_DNI]
    
    #Devolvemos la variable al programa.
    return (letra_NIF)


#Enunciado.
print("\n*Programa que obtiene la letra del NIF a partir del número de DNI.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        DNI = int(input("Introduzca su DNI (Sólo números): "))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca un DNI válido.\n") #Mostramos el error.

#Comprobamos los datos introducidos.
if (DNI > 0):

    (digitos) = leer_digitos(DNI)

    if (digitos == 8):

        #Mostramos el resultado.
        print("La letra de su NIF es:",obtener_letra_NIF(DNI),"\n")
    
    else:

        print("Error, introduzca los 8 dígitos del DNI.")

else:

    print("Error, introduzca un DNI válido.")

#FIN.
os.system("PAUSE")