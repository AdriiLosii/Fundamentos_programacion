def cuadrado(x):
	return x**2
def cubo (x):
	return x**3

def integral_definida (f,a,b,n):
    if n==0:
        sumatorio=0.0
    else:
        deltax=(b-a)/n
        sumatorio=0.0
        for i in range(n):
            sumatorio+=deltax*f(a+i*deltax)
    return sumatorio
    
inicio=float(input('Inicio del intervalo: '))
final=float(input('Final del intervalo: '))
partes=int(input('Número de rectangulos: '))
print('La integral de x**2 entre %3.2f y %3.2f es %7.3f ' %(inicio,final,integral_definida(cuadrado,inicio, final,partes)))

print('La integral de x**3 entre {0} y {1} es {2}: '.format(inicio,final,integral_definida(cubo,inicio, final,partes)))
