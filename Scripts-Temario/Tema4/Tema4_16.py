from math import *

def area_triangulo(a,b,c):
    s = (a+b+c)/2.0
    return sqrt(s*(s-a)*(s-b)*(s-c))

def angulo_alfa(a,b,c):
    s = area_triangulo(a,b,c)
    if abs(2*s/(b*c))>1:
        print("No se puede calcular el arcoseno")
    else:
        return degrees(asin(2*s/(b*c))) #o 180/pi*asin(2*s/(b*c))

def menu():
    opcion=0
    while opcion !=1 and opcion!=2:
        print('\n\n\t1) Calcular el area del triangulo')
        print('\t2) Calcular el angulo opuesto al primer lado')
        opcion=int(input('Escoge opción '))
    return opcion

def leer_lados():
    lado1=float(input('Dame el lado a '))
    lado2=float(input('Dame el lado b '))
    lado3=float(input('Dame el lado c '))
    while not(lado1+lado2>lado3 and lado1+lado3>lado2 and lado2+lado3>lado1):
        print('Los lados introducidos no pueden formar un triangulo. Intentalo otra vez')
        lado1=float(input('Dame el lado a '))
        lado2=float(input('Dame el lado b '))
        lado3=float(input('Dame el lado c '))
    return lado1,lado2,lado3

lado1,lado2,lado3=leer_lados()
s=menu()
print('Escogiste la opción ',s)
if s==1:
    resultado=area_triangulo(lado1, lado2, lado3)
    print('el resultando pedido es %5.2f' %resultado)
else:
    resultado=angulo_alfa(lado1, lado2, lado3)
    print('el resultando pedido es %5.2f' %resultado)
