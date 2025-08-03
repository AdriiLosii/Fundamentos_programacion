#Programa: Actividad2_21.py
#Propósito: Hacer un programa que nos solicite la altura de un triángulo isósceles y lo pinte con * sin salirse del ancho da pantalla (máximo 40).
#Autor: Adrián Losada Álvarez
#Fecha: 25/10/2021


#Importación de módulos.
import os

#Creamos la función.
def pintar_triangulo(altura):

    for n in range(1, (altura + 1)):
            print(" " * (altura - n) + "*" * (2*n - 1))

#Enunciado.
print("\n*Programa que pinta un triángulo con * dada una altura.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        altura = int(input("\n¿De qué altura quiere el triángulo? (Máximo 40)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

if (altura < 1 or altura > 40):

    print("Error, introduzca una altura entre 1 y 40.")

else:

    pintar_triangulo(altura)

#FIN.
os.system("PAUSE")