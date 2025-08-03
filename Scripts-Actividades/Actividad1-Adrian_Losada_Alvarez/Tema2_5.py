#Programa: Tema2_5.py
#Propósito: Escribir un programa Python que calcula el número de horas, minutos y segundos hay en X segundos.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula el número de horas, minutos y segundos.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición del número de segundos.
        segundos_inicial = int(input("Introduzca el número de segundos:\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t********************************************************")
        print("\t**Error, introduzca un valor válido para los segundos.**") #Mostramos el error.
        print("\t********************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if segundos_inicial < 0: #Miramos si el valor introducido para los segundos es negativo.

    print("Por favor, introduzca un valor positivo para los segundos.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculos:
    segundos = segundos_inicial % 60 #Utilizamos "%" (módulo) para averiguar los segundos restantes que no llegan a 1 minuto.
    minutos_inicial = segundos_inicial // 60 #Pasamos los segundos a minutos utilizando "//" para realizar una división entera.
    minutos = minutos_inicial % 60 #Utilizamos "%" (módulo) para averiguar los minutos restantes que no llegan a 1 hora.
    horas = minutos_inicial // 60 #Pasamos los minutos a horas utilizando "//" para realizar una división entera.

    #Mostramos los resultados.
    print("En",segundos_inicial,"segundos hay:")
    print(horas,"horas",minutos,"minutos",segundos,"segundos.")

#FIN