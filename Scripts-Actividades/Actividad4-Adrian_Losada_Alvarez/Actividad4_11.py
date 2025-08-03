#Programa: Actividad4_11.py
"""
Propósito:
    Dado un fichero que contiene las matrículas de los vehículos y las fechas y horas de entrada y salida del 
    tramo de 9.3 Km del Fiuco (100 Km/h) controlado por radar, construir un fichero de sanciones formado por la 
    matrícula del vehículo y la cantidad en euros de la sanción, correspondiente a cada vehículo.
        • 100€ (Velocidad entre 101-130)
        • 300€ (Velocidad entre 131-150)
        • 400€ (Velocidad entre 151-160)
        • 500€ (Velocidad entre 161-170)
        • 600€ (Velocidad >=171)
"""
#Autor: Adrián Losada Álvarez
#Fecha: 18/12/2021


#Importación de módulos.
import os
import sys

#Creamos la función.
def pide_lineas():

    #Solicitamos los datos.
    print("Escriba los datos: (Pulse ENTER dos veces seguidas para finalizar)")
    
    #Creamos un bucle infinito.
    while True:

        matricula = str.upper(input("Introduzca la matrícula del vehículo:\n")) #Guardamos la línea introducida en una variable.
        matricula = matricula.replace(" ", "") #Eliminamos los espacios en blanco.
        

        if matricula: #Si lo introducido contiene algo.
    
            validar_matricula(matricula)
            fichero_sanciones.write(matricula) #Escribimos en el fichero la matrícula introducida.

            #Definimos las variables y le damos el valor -1 para que entren en el bucle.
            hora_entrada = -1
            minuto_entrada = -1
            segundo_entrada = -1
            hora_salida = -1
            minuto_salida = -1
            segundo_salida = -1

            #Solicitamos la hora de entrada.
            while (hora_entrada < 0 or hora_entrada > 23 or minuto_entrada < 0 or minuto_entrada > 59 or segundo_entrada < 0 or segundo_entrada > 59):

                hora_entrada = int(input("Introduzca la hora de entrada: "))
                minuto_entrada = int(input("Introduzca el minuto de entrada: "))
                segundo_entrada = int(input("Introduzca el segundo de entrada: "))

            fichero_sanciones.write("   Hora de entrada = " + str(hora_entrada) + ":" + str(minuto_entrada) + ":" + str(segundo_entrada)) #Escribimos la hora de entrada en el fichero.

            segundos_total_entrada = pasar_a_segundos(hora_entrada, minuto_entrada, segundo_entrada) #Llamamos a la función para pasar todo a segundos.

            #Solicitamos la hora de salida.
            while (hora_salida < 0 or hora_salida > 23 or minuto_salida < 0 or minuto_salida > 59 or segundo_salida < 0 or segundo_salida > 59):

                hora_salida = int(input("Introduzca la hora de salida: "))
                minuto_salida = int(input("Introduzca el minuto de salida: "))
                segundo_salida = int(input("Introduzca el segundo de salida: "))

            fichero_sanciones.write("   Hora de salida = " + str(hora_salida) + ":" + str(minuto_salida) + ":" + str(segundo_salida)) #Escribimos la hora de salida en el fichero.

            segundos_total_salida = pasar_a_segundos(hora_salida, minuto_salida, segundo_salida) #Llamamos a la función para pasar todo a segundos.

            #Si la hora es: Entrada = 23:55:00, Salida = 00:10:00, sumamos 24 horas (en segundos).
            if (segundos_total_salida < segundos_total_entrada):

                segundos_total_salida = segundos_total_salida + 24*3600

            velocidad = calcular_velocidad(segundos_total_entrada, segundos_total_salida) #Llamamos a la función para calcular la velocidad en el tramo.

            asignar_sancion(velocidad) #Llamamos a la función para asignar la sanción correspondiente.

        else: #Si lo introducido no contiene nada.

            break

#Creamos la función.
def validar_matricula(matricula):

    numeros_matricula = ''
    letras_matricula = ''

    #Comprobamos que la longitud de la matricula sea 7.
    if (len(matricula) == 7):
        
        #Obtenemos los números de la matrícula.
        for i in range(7):

            if (i < 4):

                numeros_matricula = numeros_matricula + matricula[i]

            else:

                letras_matricula = letras_matricula + matricula[i]
        
        #Usamos try_except para comprobar que no se hayan introducido letras en los 4 primeros digitos.
        try:

            numeros_matricula = int(numeros_matricula)
        
        except ValueError:

            print("Error, introduzca una matrícula válida.") #Mostramos el error en la terminal.

            fichero_sanciones.write("Error, el formato de la matricula introducida es incorrecto.") #Escribimos el error en el fichero.
            
            #Mostramos el contenido del fichero.
            print("Contenido del fichero: \n")
            fichero_sanciones.seek(0) #Posicionamos el cursor al principio del archivo.
            print(fichero_sanciones.read())

            fichero_sanciones.close() #Cerramos el fichero.

            #Finalizamos el programa.
            os.system("PAUSE")
            sys.exit()

    else:

        print("Error, introduzca una matrícula válida.") #Mostramos el error en la terminal.

        fichero_sanciones.write("Error, el formato de la matricula introducida es incorrecto.") #Escribimos el error en el fichero.
        
        #Mostramos el contenido del fichero.
        print("Contenido del fichero: \n")
        fichero_sanciones.seek(0) #Posicionamos el cursor al principio del archivo.
        print(fichero_sanciones.read())

        fichero_sanciones.close() #Cerramos el fichero.

        #Finalizamos el programa.
        os.system("PAUSE")
        sys.exit()

#Creamos la función.
def pasar_a_segundos(horas, minutos, segundos):

    #Realizamos los cálculos.
    segundos_totales = horas*3600 + minutos*60 + segundos

    #Devolvemos la variable.
    return segundos_totales

#Creamos la función.
def calcular_velocidad(segundos_entrada, segundos_salida):

    #Definimos el valor de las variables.
    espacio_tramo = 9.3*1000

    tiempo_tramo = segundos_salida - segundos_entrada #Calculamos los segundos transcurridos en el tramo.

    velocidad = espacio_tramo/tiempo_tramo #Calculamos la velocidad (en m/s).

    velocidad = velocidad * 3.6 #Multiplicamos por 3.6 para pasar a km/h.

    #Devolvemos la variable.
    return round(velocidad, 3)

#Creamos la función.
def asignar_sancion(velocidad):

    if (velocidad <= 100):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sin sanción.\n")

    if (velocidad >= 101 and velocidad <= 130):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sanción = 100€\n")

    if (velocidad >= 131 and velocidad <= 150):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sanción = 300€\n")

    if (velocidad >= 151 and velocidad <= 160):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sanción = 400€\n")

    if (velocidad >= 161 and velocidad <= 170):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sanción = 500€\n")

    if (velocidad >= 171):

        fichero_sanciones.write("   Velocidad = " + str(velocidad) + "km/h" + "   Sanción = 600€\n")


#Programa principal.

#Enunciado.
print("\n*Programa que asocia sanciones a matrículas según el tiempo que tardaron en recorrer un tramo.*\n")

fichero_sanciones = open("sanciones.txt", "w+") #Abrimos el fichero.

#Llamamos a la función para solicitar los datos.
pide_lineas()

#Mostramos el contenido del fichero.
print("Contenido del fichero: \n")
fichero_sanciones.seek(0) #Posicionamos el cursor al principio del archivo.
print(fichero_sanciones.read())

#FIN.
fichero_sanciones.close() #Cerramos el fichero.

os.system("PAUSE")