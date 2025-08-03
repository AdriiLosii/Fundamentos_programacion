#Programa: Actividad3_17.py
"""
Propósito:
    Implemente un programa con vectores que contienen números binarios de 64 bits, suponiendo que el bit de la 
    posición 0 contiene el bit de signo, el bit más significativo se encuentra en la posición 1 y el menos significativo en la 63. Las 
    funciones deben incluir convertir números enteros en números binarios y viceversa, así como la suma y resta de números 
    binarios, y para multiplicar o dividir un número binario por potencias de dos (hasta 2^(32)). Para hacer la resta, deberá 
    implementar el complemento a dos de un número binario. Para multiplicar o dividir has de saber que multiplicar por una 
    potencia de dos es mover los bits a la izquierda tantas posiciones como dice el exponente, y la división consiste en el 
    desplazamiento a la derecha.
"""
#Autor: Adrián Losada Álvarez
#Fecha: 14/11/2021


#Importación de módulos.
import os
from math import floor

#Creamos la función.
def entero_a_binario (entero):

    #Realizamos los cálculos.
    binario = [0] * 63

    for i in range(62, 0, -1):

        binario[i] = floor(entero % 2)
        entero = abs(entero) / 2

    #Devolvemos el valor al programa principal.
    return binario

#Creamos la función.
def suma(binario1, binario2):

    #Realizamos los cálculos.
    suma = [0] * 63
    me_llevo = 0
    
    for i in range(62, 0, -1):

        suma[i] = floor((binario1[i] + binario2[i] + me_llevo) % 2)
        me_llevo = floor((binario1[i] + binario2[i] + me_llevo) // 2)
    
    #Devolvemos el valor al programa principal.
    return suma

#Creamos la función.
def complemento_a_2(binario):

    #Realizamos los cálculos.
    complemento = [0] * 63
    i = 62

    #Copiamos el número original hasta encontrar el primer 1.
    while (binario[i] != 1):

        complemento[i] = binario[i]
        i = i - 1
    
    complemento[i] = binario[i] #Una vez encontrado se lo asignamos al complemento a 2.

    #Escribimos el valor opuesto, si es 1 escribirá 0 y viceversa.
    for j in range(i-1, 0, -1):

        complemento[j] = (binario[j] + 1) % 2

    #Devolvemos el valor al programa principal.
    return complemento

#Creamos la función.
def multiplicacion (binario, potencia):

    #Realizamos los cálculos.
    multiplicacion = binario.copy()
    i = 0

    #Bucle para desplazar los elementos de la lista hacia la izquierda.
    while (i < potencia):

        multiplicacion.insert(len(multiplicacion),multiplicacion[0])
        multiplicacion.remove(multiplicacion[0])
        i = i + 1

    return multiplicacion

#Creamos la función.
def division (binario, potencia):

    #Realizamos los cálculos.
    division = binario.copy()
    i = 0

    #Bucle para desplazar los elementos de la lista hacia la derecha.
    while (i < potencia):

        division.insert(0,division.pop()) #.pop() elimina un elemento de la lista, si () está vacio, eliminará el último elemento de la lista.
        division[0] = 0 #"Borramos" el primer elemento de la lista cada vez que se recorre el bucle, porque si en la línea de arriba el último elemento de la lista es un 1, lo que hará será colocarlo en la primera posición de la lista.
        i = i + 1

    return division

#Creamos la función.
def binario_a_entero (binario):

    #Realizamos los cálculos
    entero = 0
    potencia = 1

    for i in range (62, 0, -1):

        entero = entero + binario[i] * potencia
        potencia = potencia * 2

    #Devolvemos el valor al programa principal.
    return entero

#Enunciado.
print("\n*Programa que convierte un número entero a binario, y realiza la suma y resta de dichos números.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        entero1 = int(input("Introduzca el primer número entero: "))
        entero2 = int(input("Introduzca el segundo número entero: "))
        potencia_multiplicar = int(input("Introduzca la potencia de 2 por la que quiere multiplicar los números: "))
        potencia_dividir = int(input("Introduzca la potencia de 2 por la que quiere dividir los números: "))

        break #Si no hay problemas al realizar las órdenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, ha ocurrido algo inesperado.\n") #Mostramos el error.

#Comprobamos que los datos introducidos sean correctos.
if (entero1 == 0 or entero2 == 0):

    print("Por favor, introduzca números distintos a 0.")

if (potencia_multiplicar < 0 or potencia_multiplicar > 32 or potencia_dividir < 0 or potencia_dividir > 32):

    print("Por favor, introduzca una potencia entre 0 y 32.")

else:

    #Llamamos a la función y asignamos el valor a las variables.
    binario1 = entero_a_binario(entero1)
    binario2 = entero_a_binario(entero2)

    #Según el signo de los números introducidos y dependiendo de cuál es mayor hacemos una cosa u otra.
    if (entero1 > 0 and entero2 > 0): #Si los dos son positivos.

        if (entero1 >= entero2):

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            suma_binario = suma(binario1, binario2)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario2)
            resta_binario = suma(binario1, complemento)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)
            
            #Asignamos los signos correspondientes.
            binario1[0] = 0
            binario2[0] = 0
            suma_binario[0] = 0
            resta_binario[0] = 0
            multi_binario1[0] = 0
            multi_binario2[0] = 0
            div_binario1[0] = 0
            div_binario2[0] = 0
        
        else:

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            suma_binario = suma(binario1, binario2)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario1)
            resta_binario = suma(binario2, complemento)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 0
            binario2[0] = 0
            suma_binario[0] = 0
            resta_binario[0] = 1
            resta_entero = resta_entero * (-1)
            multi_binario1[0] = 0
            multi_binario2[0] = 0
            div_binario1[0] = 0
            div_binario2[0] = 0

    if (entero1 < 0 and entero2 < 0): #Si los dos son negativos.

        if (entero1 >= entero2):

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            suma_binario = suma(binario1, binario2)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario1)
            resta_binario = suma(binario2, complemento)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 1
            suma_binario[0] = 1
            suma_entero = suma_entero * (-1)
            resta_binario[0] = 0
            multi_binario1[0] = 1
            multi_entero1 = multi_entero1 * (-1)
            multi_binario2[0] = 1
            multi_entero2 = multi_entero2 * (-1)
            div_binario1[0] = 1
            div_entero1 = div_entero1 * (-1)
            div_binario2[0] = 1
            div_entero2 = div_entero2 * (-1)
        
        else:

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            suma_binario = suma(binario1, binario2)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario2)
            resta_binario = suma(binario1, complemento)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 1
            suma_binario[0] = 1
            suma_entero = suma_entero * (-1)
            resta_binario[0] = 1
            resta_entero = resta_entero * (-1)
            multi_binario1[0] = 1
            multi_entero1 = multi_entero1 * (-1)
            multi_binario2[0] = 1
            multi_entero2 = multi_entero2 * (-1)
            div_binario1[0] = 1
            div_entero1 = div_entero1 * (-1)
            div_binario2[0] = 1
            div_entero2 = div_entero2 * (-1)

    if (entero1 < 0 and entero2 > 0): #Si el primero es negativo y el segundo positivo.

        if (abs(entero1) >= entero2):

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario2)
            suma_binario = suma(binario1, complemento)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            resta_binario = suma(binario1, binario2)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 0
            suma_binario[0] = 1
            suma_entero = suma_entero * (-1)
            resta_binario[0] = 1
            resta_entero = resta_entero * (-1)
            multi_binario1[0] = 1
            multi_entero1 = multi_entero1 * (-1)
            multi_binario2[0] = 0
            div_binario1[0] = 1
            div_entero1 = div_entero1 * (-1)
            div_binario2[0] = 0
        
        else:

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario1)
            suma_binario = suma(binario2, complemento)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            resta_binario = suma(binario1, binario2)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 0
            suma_binario[0] = 0
            resta_binario[0] = 1
            resta_entero = resta_entero * (-1)
            multi_binario1[0] = 1
            multi_entero1 = multi_entero1 * (-1)
            multi_binario2[0] = 0
            div_binario1[0] = 1
            div_entero1 = div_entero1 * (-1)
            div_binario2[0] = 0

    if (entero1 > 0 and entero2 < 0): #Si el primero es positivo y el segundo negativo.

        if (entero1 <= abs(entero2)):

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario1)
            suma_binario = suma(binario2, complemento)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            resta_binario = suma(binario1, binario2)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 0
            suma_binario[0] = 1
            suma_entero = suma_entero * (-1)
            resta_binario[0] = 1
            multi_binario1[0] = 0
            multi_binario2[0] = 1
            multi_entero2 = multi_entero2 * (-1)
            div_binario1[0] = 0
            div_binario2[0] = 1
            div_entero2 = div_entero2 * (-1)
        
        else:

            #SUMA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            complemento = complemento_a_2(binario2)
            suma_binario = suma(binario1, complemento)
            suma_entero = binario_a_entero(suma_binario)

            #RESTA:
            #Llamamos a las funciones y asignamos el valor a las variables.
            resta_binario = suma(binario1, binario2)
            resta_entero = binario_a_entero(resta_binario)

            #MULTIPLICACIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            multi_binario1 = multiplicacion(binario1, potencia_multiplicar)
            multi_entero1 = binario_a_entero(multi_binario1)
            multi_binario2 = multiplicacion(binario2, potencia_multiplicar)
            multi_entero2 = binario_a_entero(multi_binario2)

            #DIVISIÓN:
            #Llamamos a las funciones y asignamos el valor a las variables.
            div_binario1 = division(binario1, potencia_dividir)
            div_entero1 = binario_a_entero(div_binario1)
            div_binario2 = division(binario2, potencia_dividir)
            div_entero2 = binario_a_entero(div_binario2)

            #Asignamos los signos correspondientes.
            binario1[0] = 1
            binario2[0] = 0
            suma_binario[0] = 0
            resta_binario[0] = 1
            multi_binario1[0] = 0
            multi_binario2[0] = 1
            multi_entero2 = multi_entero2 * (-1)
            div_binario1[0] = 0
            div_binario2[0] = 1
            div_entero2 = div_entero2 * (-1)

    #Mostramos los números enteros convertidos a binarios.
    print("\nEl primero número convertido a binario es: ",*binario1)
    print("El segundo número convertido a binario es: ",*binario2, "\n")


    #Mostramos todos los resultados:

    #SUMA:
    #Mostramos la suma de los números binarios.
    print("La suma (en binario) de los números quedaría:",*suma_binario)
    #Mostramos el valor en forma entera.
    print("Que en forma de entera sería:",suma_entero, "\n")

    #RESTA:
    #Mostramos la resta de los número binarios.
    print("La resta (en binario) de los números quedaría:",*resta_binario)
    #Mostramos el valor en forma entera.
    print("Que en forma entera sería:",resta_entero, "\n")

    #MULTIPLICACIÓN:
    #Mostramos la múltiplicación del primer número.
    print("La multiplicación (en binario) del primer número por 2 ^ (",potencia_multiplicar,") quedaría:",*multi_binario1)
    #Mostramos el valor en forma entera.
    print("Que en forma entera sería:",multi_entero1)
    #Mostramos la múltiplicación del segundo número.
    print("La multiplicación (en binario) del segundo número por 2 ^ (",potencia_multiplicar,") quedaría:",*multi_binario2)
    #Mostramos el valor en forma entera.
    print("Que en forma entera sería:",multi_entero2, "\n")

    #DIVISIÓN:
    #Mostramos la división del primer número.
    print("La división (en binario) del primer número entre 2 ^ (",potencia_dividir,") quedaría:",*div_binario1)
    #Mostramos el valor en forma entera.
    print("Que en forma entera sería:",div_entero1)
    #Mostramos la división del segundo número.
    print("La división (en binario) del segundo número entre 2 ^ (",potencia_dividir,") quedaría (aproximadamente):",*div_binario2)
    #Mostramos el valor en forma entera.
    print("Que en forma entera sería (aproximadamente):",div_entero2, "\n")

#FIN.
os.system("PAUSE")