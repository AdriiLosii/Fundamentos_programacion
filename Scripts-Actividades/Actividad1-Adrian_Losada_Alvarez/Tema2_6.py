#Programa: Tema2_6.py
#Propósito: Escriba un programa en Python que calcule el capital producido por un capital de X Euros, después de un año depositado a una tasa de interés del i%.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula el capital producido después de un año depositado a una tasa de interés dada.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        valor_inicial = float(input("¿Cuánto es el capital a depositar?\n"))
        interes = float(input("¿Cuál es la tasa de interés? (...%)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if valor_inicial < 0 or interes < 0: #Miramos si los valores introducidos son negativos.

    print("Por favor, introduzca valores positivos.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Realizamos los cálculos.
    valor_final = (valor_inicial * (interes / 100)) + valor_inicial #El interés se divide por 100 para usarlo como porcentaje en la operación.
    capital_producido = valor_final - valor_inicial #Hacemos una resta para saber el capital producido.

    #Mostramos los resultados.
    print("El capital final después de 1 año depositado a una tasa de interés del",interes,"% es de:",valor_final)
    print("Por lo tanto el capital producido es de:",capital_producido)

#FIN