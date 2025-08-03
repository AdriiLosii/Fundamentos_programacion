#Programa: Tema2_4.py
#Propósito: Escriba un programa en Python que calcule las raíces reales de una ecuación de 2° grado.
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que resuelve ecuaciones de 2º grado.\n")

#La ecuación de 2º grado será de la forma: ax^2 + bx + c = 0, por lo que será necesario solicitar el valor de las constantes a, b y c.

#Para resolver la ecuación de 2º grado es necesario hacer una raíz cuadrada, por lo que importaremos esta desde math.
from math import sqrt

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de los valores de las constantes de la ecuación de 2º grado.
        print("Ecuación: a X^2 + b X + c = 0")
        a = float(input("¿Cuál es el valor de la constante cuadrática (a)?\n"))
        print("Ecuación:",a,"X^2 + b X + c = 0")
        b = float(input("¿Cuál es el valor de la constante lineal (b)?\n"))
        print("Ecuación:",a,"X^2 +",b,"X + c = 0")
        c = float(input("¿Cuál es el valor del término independiente (c)?\n"))
        print("Ecuación:",a,"X^2 +",b,"X +",c,"= 0")

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**********************************************************")
        print("\t**Error, introduzca valores válidos para las constantes.**") #Mostramos el error.
        print("\t**********************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.


if a==0: #Miramos si a==0, ya que por la forma de la formula nos quedaría una división por 0.

    print("La ecuación es de primer grado (a=0), no se puede resolver mediante la fórmula de las ecuaciones de segundo grado (división por 0).") #Mostramos el problema.
    print("Nueva ecuación de primer grado:",b,"X +",c,"= 0.") #Mostramos la nueva ecuación.

    #Le pedimos al programa que intente hacer las operaciones.
    try:

        #Cálculos.
        raiz = (-c/b)

        #Mostramos el resultado.
        print("El resultado es:",round(raiz,3))

    #En el caso de que ocurran excepciones, las tratamos.
    except:

        if c != 0: #Si b==0 y c!=0.

            #Indicamos el error.
            print("La ecuación no tiene solución.")

        else: #Si b==0 y c==0, INDETERMINACIÓN: 0/0

            #Indicamos el error.
            print("Indeterminación (0 / 0), la ecuación tiene infinitas soluciones.")

else: #Si a!=0

    if b==0: #Miramos si b==0, ya que si es así la fórmula cambia.

        if c==0: #Miramos si c==0.

            print("Nueva ecuación:",a,"x^2 = 0.") #Mostramos la nueva ecuación.
            print("La ecuación solo tiene una única raíz y es 0.") #Motramos el resultado (si b==0 y c==0 la solución siempre va a ser 0).

        else: #Si c!=0

            print("Nueva ecuación:",a,"x^2 +",c,"= 0.") #Mostramos la nueva ecuación.

            if a > 0: #Miramos si "a" es positivo (En este paso no miramos si a==0 ya que lo habríamos detectado en la línea 35).

                if c > 0: #Miramos si "c" es positivo.

                    #Mostramos la respuesta.
                    print("La ecuación no tiene raíces en los números reales (radicando negativo).")

                else: #Pero si "c" es negativo

                    #Cálculos.
                    raiz_positiva = +sqrt(-c/a) #Parte positiva.
                    raiz_negativa = -sqrt(-c/a) #Parte negativa.

                    #Mostramos los resultados.
                    print("Las raíces de la ecuación de 2º grado son:")
                    print("Raíz 1:",round(raiz_positiva,3))
                    print("Raíz 2:",round(raiz_negativa,3))

            else: #Pero si "a" es negativo. (En este paso tampoco miramos si a==0 por la misma razón que en la línea 75).

                if c > 0: #Miramos si "c" es positivo.

                    #Cálculos.
                    raiz_positiva = +sqrt(-c/a) #Parte positiva.
                    raiz_negativa = -sqrt(-c/a) #Parte negativa.

                    #Mostramos los resultados.
                    print("Las raíces de la ecuación de 2º grado son:")
                    print("Raíz 1:",round(raiz_positiva,3))
                    print("Raíz 2:",round(raiz_negativa,3))

                else: #Pero si "c" es negativo.

                    #Mostramos la respuesta.
                    print("La ecuación no tiene solución en los números reales (radicando negativo).")

    else: #Pero si b!=0.

        if c==0: #Miramos si c==0, si es así habría que aplicar otra fórmula distinta.

            print("Se trata de una ecuación incompleta (c=0).") #Informamos en pantalla.
            print("Nueva ecuación:",a,"x^2 +",b,"x = 0.") #Mostramos la nueva ecuación.

            #Cálculos.
            raiz_1 = 0 #Cálculo de la primera raíz (Siempre es 0).
            raiz_2 = (-b/a) #Cálculo de la segunda raíz (En este paso tampoco miramos si a==0 por la misma razón que en la línea 75).

            #Mostramos los resultados.
            print("Las raíces de la ecuación de segundo grado son:")
            print("Raíz 1:",round(raiz_1,3))
            print("Raíz 2:",round(raiz_2,3))

        else: #Pero si c!=0.

            #Antes de aplicar la fórmula debemos de comprobar que el radicando sea positivo.
            if ((b**2)-(4*a*c)) < 0: #Si el radicando es negativo.

                #Mostramos los resultados.
                print("La solución no pertenece a los números reales (radicando negativo).")

            elif ((b**2)-(4*a*c)) > 0: #Si el radicando es positivo.

                #Cálculos.
                raiz_positiva = ((-b+sqrt(b**2-(4*a*c)))/(2*a)) #Parte positiva.
                raiz_negativa = ((-b-sqrt(b**2-(4*a*c)))/(2*a)) #Parte negativa.

                #Mostramos los resultados.
                print("Las raíces de la ecuación de 2º grado son:")
                print("Raíz 1:",round(raiz_positiva,3))
                print("Raíz 2:",round(raiz_negativa,3))

            elif ((b**2)-(4*a*c)) == 0: #Si el radicando es igual a 0 (Raíz única).

                #Cálculos.
                raiz = ((-b)/(2*a)) #Solo hacemos una operación por ser raíz única (no escribimos la raíz ya que da 0).

                #Mostramos el resultado.
                print("La raíz de la ecuación de segundo grado es única y es:")
                print("Raíz:",round(raiz,3))

#FIN