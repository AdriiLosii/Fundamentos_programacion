print("Programa para la resolución de una ecuación de primer grado ax+b=0")

#pedimos los valores
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))

try:
    x=-b/a
    print("el resultado es ", x)
except:
    if b!=0:
        print("La ecuación no tiene solución")
    else:
        print("La ecuación  tiene infinitas soluciones")
