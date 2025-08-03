#Deseamos diseñar un programa que aplique el método de la bisección a la búsqueda de un cero de la función f(x)=x**2-2*x-2 en el intervalo [0.5,3.5]
def f(x):
    return x**2-2*x-2

def biseccion(a,b,epsilon=1e-5):
    c=(a+b)/2
    while f(c)!=0 and b-a > epsilon:
        if f(a)*f(c)>0:
            a=c
        elif f(b)*f(c)>0:
            b=c
        c=(a+b)/2
    return c

print('El cero esta en: ',biseccion(0.5,3.5,1e-10))

print('El cero esta en: ',biseccion(0.5,3.5))