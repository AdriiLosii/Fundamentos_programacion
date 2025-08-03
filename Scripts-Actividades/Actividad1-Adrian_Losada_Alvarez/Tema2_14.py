#Programa: Tema2_14.py
#Propósito: Haz un programa que calcule la fuerza de atracción de las masas de dos cuerpos dada una distancia d.
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que calcula la fuerza de atracción de dos cuerpos a una distancia dada.\n")

#Asociamos los valores de las constantes a las variables.
G = 6.673e-8

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        masa1 = float(input("¿Qué masa tiene el cuerpo 1? (En gramos)\n"))
        masa2 = float(input("¿Qué masa tiene el cuerpo 2? (En gramos)\n"))
        distancia = float(input("¿Qué distancia están separadas las masas entre sí? (En centímetros)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if masa1 < 0 or masa2 < 0: #Miramos si los valores introducidos son negativos.

    print("Por favor, introduzca valores positivos para las masas.") #Mostramos el mensaje.

elif distancia == 0: #Miramos si la distancia dada es 0.

    print("Error, división por cero.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculos.
    F = ((G * masa1 * masa2) / (abs(distancia) ** 2))

    #Mostramos el resultado.
    print("La fuerza de atracción que actúa sobre los dos cuerpos separados por una distancia de",abs(distancia),"centímetros es de",F,"N.")

#FIN