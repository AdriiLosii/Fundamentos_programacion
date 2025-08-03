#Programa: Tema2_2.py
#Propósito: Escribir un programa en Python que calcule la velocidad de un proyectil que recorre un espacio determinado en un tiempo. Exprese el resultado en metros/segundo.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula la velocidad de un proyectil.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos (en metros y segundos).
        distancia = float(input("¿Qué distancia recorre el proyectil? (En metros)\n"))
        tiempo = float(input("¿En cuánto tiempo recorre dicha distancia? (En segundos)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if distancia < 0: #Miramos si el valor introducido para la distancia es negativo.

    print("Por favor, introduzca un valor positivo para la distancia.") #Mostramos el mensaje.

elif tiempo <= 0: #Miramos si el valor introducido para el tiempo es negativo.

    print("Por favor, introduzca un valor positivo distinto de cero para el tiempo.")

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculo de la velocidad del proyectil.
    resultado = distancia / tiempo

    #Mostramos el resultado en pantalla.
    print("La velocidad del proyectil es:",round(resultado,3),"metros/segundo.")

#FIN