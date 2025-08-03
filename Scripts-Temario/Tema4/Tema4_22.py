def integral_x2 (a,b,n):
    if n==0:
        sumatorio=0.0
    else:
        deltax=(b-a)/n
        sumatorio=0.0
        for i in range(n):
            sumatorio+=deltax*(a+i*deltax)**2
    return sumatorio

inicio=float(input('Inicio del intervalo: '))
final=float(input('Final del intervalo: '))
partes=int(input('Número de rectangulos: '))
print('La integral de x**2 entre %3.2f y %3.2f ' %(inicio,final), end=' ')
print('vale aproximadamente {0}'.format(integral_x2(inicio,final,partes)))
