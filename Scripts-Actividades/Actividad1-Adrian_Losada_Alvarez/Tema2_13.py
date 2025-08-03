#Programa: Tema2_13.py
#Propósito: 
"""
Realice un programa en Python para calcular el volumen del cuerpo geométrico 
que se obtiene al restar a un cilindro de radio r cm y altura h1, un cono de 
generatriz g cm, radio r cm y altura h2 menor que la del cilindro.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que calcula el volumen del cuerpo geométrico comprendido entre un cilidro y un cono.\n")

#Importamos del módulo math la constante pi.
from math import pi,sqrt

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        radio = float(input("¿Cuál es el radio del cilindro/cono?\n"))
        altura_cilindro = float(input("¿Qué altura tiene el cilindro?\n"))
        generatriz_cono = float(input("¿Cuánto mide la generatriz del cono?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if radio < 0 or altura_cilindro < 0 or generatriz_cono < 0: #Miramos si los valores introducidos son negativos.

    print("Por favor, introduzca valores positivos para las medidas.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Cálculos.
    altura_cono = sqrt(generatriz_cono ** 2 - radio ** 2) #Como nos dan la generatriz y el radio del cono, podemos calcular fácilmente la altura.

    if altura_cono > altura_cilindro: #Miramos si la altura del cono es mayor que la del cilindro.

        print("Error, la altura del cono es mayor que la altura del cilindro.") #Mostramos el error.
    
    else: #Si la altura del cono es menor, el programa sigue.
        
        #Cálculos.
        volumen_cilindro = altura_cilindro * pi * radio ** 2 #Calculamos el volumen del cilindro.
        volumen_cono = 1 / 3 * pi * radio ** 2 * altura_cono #Calculamos el volumen del cono.
        volumen_encerrado = volumen_cilindro - volumen_cono #Calculamos el volumen del cuerpo geométrico encerrado.

        #Mostramos el resultado.
        print("El volumen del cuerpo geométrico es de",round(volumen_encerrado,3),"centímetros al cubo.")

#FIN