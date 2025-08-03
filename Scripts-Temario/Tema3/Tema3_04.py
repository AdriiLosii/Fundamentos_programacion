print("Programa para la resolución de una ecuación de primer grado ax+b=0")

#pedimos los valores
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))

#calculamos la raíz de la ecuación
if a!=0:
    x=-b/a
    print("el resultado es ", x)
else:
     print("No existe ecuación, ya que a vale 0")