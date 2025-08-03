#Programa: Xullo_01.py
"""
Propósito:
    En el servicio de alquiler de bicicletas de la Universidad de Santiago, el usuario tiene 
    que indicar al final de mes el número de veces que utilizó la bicicleta en el campus y el 
    período de tiempo horas:minutos:segundos que empleó en cada recorrido. El 
    programa calculará el número de segundos totales por recorrido y los multiplicará por 
    el coste. El coste por segundo es de 0,001 €.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 05/01/2022


#Importación de módulos.
import os

#Creamos la función.
def preguntar_periodo(veces):

    periodo = [] #Creamos una lista vacía.

    #Solicitamos los datos.
    for i in range(veces):

        while True: #Generamos un bucle en el programa.

            try: #Le pedimos al programa que intente realizar las siguientes órdenes.

                #Le damos el valor -1 para que entren en el bucle de validación.
                horas = -1
                minutos = -1
                segundos = -1

                #Petición de datos validada.
                while (horas < 0 or horas > 23):

                    horas = int(input("Introduzca las horas para la vez %i: " %(i)))
                
                while (minutos < 0 or minutos > 59):

                    minutos = int(input("Introduzca las minutos para la vez %i: " %(i)))

                while (segundos < 0 or segundos > 59):

                    segundos = int(input("Introduzca las segundos para la vez %i: " %(i)))

                print() #Salto de línea.
                
                tiempos = (horas, minutos, segundos) #Añadimos los datos a la tupla.

                periodo.append(tiempos) #Añadimos los datos a la lista.
                
                break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

            except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

                print("Error, introduzca números enteros para los tiempos.") #Mostramos el error.

    return periodo #Devolvemos la variable al programa principal.

#Creamos la función.
def segundos_por_vez(periodo):

    totales = [] #Creamos la lista vacía.
    segundos_totales_vez = [] #Creamos una lista vacía

    for i in range(len(periodo)):

        segundos_totales_vez.append(periodo[i][0]*3600 + periodo[i][1]*60 + periodo[i][2])
    
    totales = list(zip(periodo, segundos_totales_vez)) #Unimos las 2 listas.

    return totales #Devolvemos la variable al programa principal.

#Creamos la función.
def calcular_seg_totales(totales):

    segundos_totales = 0

    #Realizamos los cálculos.
    for i in range(len(totales)):

        print("Segundos periodo %i = %i" % (i, totales[i][1]))
        segundos_totales = segundos_totales + totales[i][1]

    return segundos_totales #Devolvemos la variable al programa principal.

#Creamos la función.
def calcular_costo(segundos_totales):

    costo = round(segundos_totales * 0.001, 2)

    return costo #Devolvemos la variable al programa principal.
    

#Enunciado.
print("\n*Programa que calcula el costo del alquiler de bicicletas de la USC.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        veces = -1

        #Petición de datos.
        while (veces < 0):

            veces = int(input("¿Cuántas veces utilizó el alquiler de bicicletas del campus?\n"))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("Error, ha ocurrido algo inesperado.\n") #Mostramos el error.

if (veces == 0):

    print("No tiene que pagar nada, que tenga un buen día!")

print("\nNúmero de veces que se usó:",veces,"\n")

periodo = preguntar_periodo(veces) #Llamamos a la función para obtener los tiempos de uso.

totales = segundos_por_vez(periodo) #Llamamos a la función para calcular los segundos totales de cada vez.

segundos_totales = calcular_seg_totales(totales) #Llamamos a la función para calcular los segundos totales.

costo = calcular_costo(segundos_totales) #Llamamos a la función para calcular el costo.

#Mostramos los resultados.
print("La lista Totales ordenada es:",sorted(totales))
print("Segundos totales:",segundos_totales)
print("Coste total: %f€" % costo)

#FIN.
os.system("PAUSE")