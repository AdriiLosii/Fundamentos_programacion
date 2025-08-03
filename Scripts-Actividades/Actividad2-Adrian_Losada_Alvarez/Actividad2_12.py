#Programa: Actividad2_12.py
"""
Propósito:
En un parking nos encargan un programa para cobrar en el cajero. El programa leerá los datos de la hora de entrada 
(hora, minuto y segundos) y calculará el tiempo que estuvo el usuario en el parking comparando con hora actual (hora, 
minuto y segundos), y calculará la cantidad a abonar a razón de 0,000277778 € el segundo transcurrido (como máximo son 
24€ al día). Después leerá la cantidad en € que nos da el usuario para pagar, y calculará lo que tiene que devolver
"""
#Autor: Adrián Losada Álvarez
#Fecha: 22/10/2021


#Importación de módulos.
import os
import math
from datetime import datetime
from datetime import timedelta

#Creamos nuestra función.
def precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s):

    #Calculamos la diferencia.
    año = año_s - año_e
    mes = mes_s - mes_e
    dia = dia_s - dia_e
    h = h_s - h_e
    m = m_s - m_e
    seg = seg_s - seg_e

    #Separamos en segundos y en días.
    seg_totales = (h * 3600) + (m * 60) + seg
    dia_seg = seg_totales // 86400
    dia_totales = (año * 365) + (mes * 30) + dia + dia_seg

    #Calculamos el precio de los segundos y de los días y los sumamos para el total.
    precio_dia = dia_totales * 24
    precio_seg = seg_totales * 0.000277778
    precio = precio_dia + precio_seg

    #Devolvemos el valor al programa.
    return (precio)

def cambio(x):

    #Iniciamos con todas las variables en 0.
    billete_10 = 0
    billete_5 = 0
    moneda_2euro = 0
    moneda_1euro = 0
    moneda_50 = 0
    moneda_20 = 0
    moneda_10 = 0
    moneda_5 = 0
    moneda_2 = 0
    moneda_1 = 0

    #Realizamos los cálculos.
    #En algunos casos se utiliza if en lugar de while porque son cambios únicos.
    while (x >= 10):

        billete_10 = billete_10 + 1
        x = x - 10
    
    if (x >= 5):

        billete_5 = billete_5 + 1
        x = x - 5

    while (x >= 2):

        moneda_2euro = moneda_2euro + 1
        x = x - 2

    if (x >= 1):

        moneda_1euro = moneda_1euro + 1
        x = x - 1

    if (x >= 0.50):

        moneda_50 = moneda_50 + 1
        x = x - 0.50

    while (x >= 0.20):

        moneda_20 = moneda_20 + 1
        x = x - 0.20

    if (x >= 0.10):

        moneda_10 = moneda_10 + 1
        x = x - 0.10

    if (x >= 0.05):

        moneda_5 = moneda_5 + 1
        x = x - 0.05

    while (x >= 0.02):

        moneda_2 = moneda_2 + 1
        x = x - 0.02

    if (math.ceil(x) >= 0.01):

        moneda_1 = moneda_1 + 1
        x = x - 0.01

    #Devolvemos el valor de las variables al programa.
    return (billete_10, billete_5, moneda_2euro, moneda_1euro, moneda_50, moneda_20, moneda_10, moneda_5, moneda_2, moneda_1)

#Enunciado.
print("\n*Programa que calcula la cantidad a abonar de un parking y devuelve un cambio según el dinero dado.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        print("¿Cuando entró al parking?\n")
        h_e = int(input("Hora: "))
        m_e = int(input("Minuto: "))
        seg_e = int(input("Segundo: "))
        dia_e = int(input("Día: "))
        mes_e = int(input("Mes: "))
        año_e = int(input("Año: "))

        #Creamos una variable con los datos introducidos.
        fecha_entrada = datetime(año_e, mes_e, dia_e, h_e, m_e, seg_e)

        print("\n¿Cuándo salió del parking?\n")
        h_s = int(input("Hora: "))
        m_s = int(input("Minuto: "))
        seg_s = int(input("Segundo: "))
        dia_s = int(input("Día: "))
        mes_s = int(input("Mes: "))
        año_s = int(input("Año: "))

        #Creamos una variable con los datos introducidos.
        fecha_salida = datetime(año_s, mes_s, dia_s, h_s, m_s, seg_s)

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

#Comprobamos los datos introducidos.
if ((año_e or año_s) < 0 or (mes_e or mes_s) < 0 or (mes_e or mes_s) > 12 or (dia_e or dia_s) < 0 or (dia_e or dia_s) > 30 or (h_e or h_s) < 0 or (h_e or h_s) > 23 or (m_e or m_s) < 0 or (m_e or m_s) > 59 or (seg_e or seg_s) < 0 or (seg_e or seg_s) > 59):

    print("\nError, introduzca una hora válida.\n") #Mostramos el error.

else:

    #Comprobamos las fechas introducidas.
    if (fecha_entrada > fecha_salida):

        print("\nLa fecha de entrada no puede ser posterior a la actual.\n") #Mostramos el error.

    else:

        #Cálculamos el tiempo transcurrido.
        tiempo_transcurrido = fecha_salida - fecha_entrada

        #Mostramos la hora introducida y la actual.
        print("\nHora y fecha introducida:",fecha_entrada,"\n")
        print("Hora y fecha actual:",fecha_salida,"\n")
        print("Tiempo en el parking: ",tiempo_transcurrido,"\n")
        print("El precio será de:",round(precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s),2),"€\n")

        while True: #Generamos un bucle en el programa.

            try: #Le pedimos al programa que intente realizar las siguientes órdenes.

                #Petición de datos.
                dinero = float(input("¿Con qué cantidad pagará?\n"))

                break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

            except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

                print("\nError, introduzca valores válidos.\n") #Mostramos el error.

        #Comprobamos los datos introducidos.
        if (dinero < round(precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s),2)):

            print("\n\tDinero insuficiente.\n")
        
        elif (dinero == round(precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s),2)):

            print("\n\t¡Muchas gracias!\n")

        elif (dinero > round(precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s),2)):

            vueltas = dinero - round(precio(año_e, mes_e, dia_e, h_e, m_e, seg_e, año_s, mes_s, dia_s, h_s, m_s, seg_s),2)

            #Asociamos cada variable del programa con el de la función (en el orden correspondiente).
            (billete_10, billete_5, moneda_2euro, moneda_1euro, moneda_50, moneda_20, moneda_10, moneda_5, moneda_2, moneda_1) = cambio(vueltas)

            #Mostramos el resultado.
            print("\nAquí tiene el cambio:",vueltas,"€\n")
            print("Billetes de 10€ =",billete_10)
            print("Billetes de 5€ =",billete_5)
            print("Monedas de 2€ =",moneda_2euro)
            print("Monedas de 1€ =",moneda_1euro)
            print("Monedas de 50 cent =",moneda_50)
            print("Monedas de 20 cent =",moneda_20)
            print("Monedas de 10 cent =",moneda_10)
            print("Monedas de 5 cent =",moneda_5)
            print("Monedas de 2 cent =",moneda_2)
            print("Monedas de 1 cent =",moneda_1)
            print("\n\t¡Muchas gracias!\n")

#FIN.
os.system("PAUSE")