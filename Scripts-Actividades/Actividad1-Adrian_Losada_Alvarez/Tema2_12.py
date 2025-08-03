#Programa: Tema2_12.py
#Propósito: Haga un programa que lea un número real y escriba la parte decimal de ese número.
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que escribe la parte decimal de un número dado.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        x = float(input("Escriba un número decimal:\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

#Mostramos la respuesta.
print("La parte decimal de",x,"es:",(x - int(x)))

#FIN