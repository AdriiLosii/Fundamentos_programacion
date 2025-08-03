#Programa: Tema2_9.py
#Propósito: Escribir un programa en Python para calcular el área de un rectángulo a partir de sus coordenadas (X1, Y1) Y (X2, Y2)
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula el área de un rectángulo a partir de las coordenadas dadas.\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Solicitud de datos.
        x1 = float(input("¿Cuál es el valor de X en el primer punto?\n"))
        y1 = float(input("¿Cuál es el valor de Y en el primer punto?\n"))
        x2 = float(input("¿Cuál es el valor de X en el segundo punto?\n"))
        y2 = float(input("¿Cuál es el valor de Y en el segundo punto?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t***********************************************************")
        print("\t**Error, introduzca valores válidos para las coordenadas.**") #Mostramos el error.
        print("\t***********************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

#Cálculo de la base del rectángulo.
base = x1 - x2

#Cálculo de la altura del rectángulo.
altura = y1 - y2

#Una vez obtenida la base y la altura, aplicamos la fórmula para calcular el área del rectángulo.
area = abs(base) * abs(altura) #Utilizamos el valor absoluto de la diferencia para evitar que nos quede un area negativa.

#Mostramos el resultado
print("El área del rectangulo con coordenadas",(x1,y1),"y",(x2,y2),"es de",area,"unidades al cuadrado.")

#FIN