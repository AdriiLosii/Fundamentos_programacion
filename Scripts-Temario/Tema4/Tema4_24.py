from math import factorial,pow,pi,sin,cos
def senox(x,epsilon):
    termino=x
    n=1
    seno=0.0
    signo=1
    while termino>epsilon:
        seno+=termino*signo
        termino=pow(x,2*n+1)/factorial(2*n+1)
        print(n,termino)
        n+=1
        signo*=-1
    return seno

def cosenox(x,epsilon):
    termino=1.0
    n=1
    coseno=0.0
    signo=1
    while termino>epsilon:
        coseno+=termino*signo
        termino=pow(x,2*n)/factorial(2*n)
        n+=1
        signo*=-1
    return coseno

angulo=float(input('Introduzca el ángulo: '))
angulo*=pi/180
error=float(input('Introduzca el error: '))
print('El seno por Taylor es ',senox(angulo,error),' y con sin es ',sin(angulo))
print('\n\nEl coseno por Taylor es ',cosenox(angulo,error),' y con cos es ',cos(angulo))
