# Tema3_26
numero=float(input('Dame un numero: '))

for n in range(2,101):
    #print('La raiz {0}-ésima de {1} es {2}'.format(n,numero,numero**(1/n)))
    print('La raiz %d-ésima de %5.2f es %e' %(n,numero,numero**(1/n)))