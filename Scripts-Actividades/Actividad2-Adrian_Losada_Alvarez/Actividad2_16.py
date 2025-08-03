#Programa: Actividad2_16.py
#Propósito: Utilizad la serie infinita de Nilakantha, que sirve para calcular Pi.
#Autor: Adrián Losada Álvarez
#Fecha: 24/10/2021


#Importación de módulos.
import os

#Creamos la función.
def nilakantha(error):

    #Valores iniciales de las variables.
    pi = 3 #Le damos el valor inicial 3 ya que según la fórmula, el primer término es 3.
    signo = 1 #Le damos el valor inicial (-1) para que el primer término sea positivo.
    n = 5 #Le damos el valor 3 para "compensar" la línea 24 y que empiece en n = 2.
    fraccion = 4 / (2*3*4)

    #Realizamos los cálculos.
    while (fraccion >= error):

        pi = pi + (fraccion * signo)
        n = n - 1 #Le quitamos 1 cifra al valor de n ya que al realizar el bucle n recibe 1 valor de más.
        tope = n + 2 #Creamos una variable distinta de n para crear un tope en los divisores.
        divisor = 1 #Le volvemos a dar el valor 1 al divisor para "reiniciarlo".

        while (n <= tope):

            divisor = divisor * n
            n = n + 1

        fraccion = 4 / (divisor)
        signo = signo * (-1)

    #Devolvemos el valor de Pi a la función.    
    return (pi)

#Enunciado.
print("\n*Programa que calcula el valor de Pi mediante la serie infinita de Nilakantha.*\n")

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        error = float(input("¿Qué error quiere cometer?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\nError, introduzca valores válidos.\n") #Mostramos el error.

if (error < 0):

    print("Error, el valor del error debe ser un número positivo.")

else:

    #Llamamos a la función y mostramos el resultado.
    print("El valor de Pi con un error de",error,"es de:",nilakantha(error),"\n")

#FIN.
os.system("PAUSE")