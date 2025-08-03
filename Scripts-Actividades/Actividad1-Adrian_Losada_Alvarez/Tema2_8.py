#Programa: Tema2_8.py
#Propósito: Escribir un programa en Python que calcule el equivalente en pies de una longitud en metros.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que pasa de metros a pies.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Solicitud de datos.
        metros = float(input("Escibra la longitud en metros que desea pasar a pies:\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t******************************************************")
        print("\t**Error, introduzca un valor válido para los metros.**") #Mostramos el error.
        print("\t******************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

#Conversiones.
pulgadas = metros * 39.27 #Pasamos los metros a pulgadas.
pies = pulgadas / 12 #Pasamos las pulgadas a pies.

#Mostramos el resultado.
print(metros,"metros equivalen a",round(pies,3),"pies.")

#FIN