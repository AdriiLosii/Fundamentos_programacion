#Programa: Tema2_10.py
#Propósito: Un cohete se lanza verticalmente con una velocidad de V m/s. Calcular la velocidad el cabo de t segundos usando un programa en Python
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que calcula la velocidad de un cohete en un instante dado.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        velocidad_inicial = float(input("¿Con que velocidad despega el cohete? (En m/s)\n"))
        tiempo = float(input("¿En que instante quieres saber su velocidad? (En segundos)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if velocidad_inicial < 0 or tiempo < 0: #Miramos si los valores introducidos son negativos.
    
    print("Por favor, introduzca valores positivos.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Calculamos la velocidad en el instante que se pide.
    velocidad_instant = (velocidad_inicial) - (9.81 * tiempo)

    #Mostramos la respuesta.
    print("La velocidad del cohete a los",tiempo,"segundos es de",round(velocidad_instant,3),"m/s.")

#FIN