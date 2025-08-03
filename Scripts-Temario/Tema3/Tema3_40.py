n=-1
while n<2:
    n=int(input('Dame un numero entero positivo y >1 '))

for divisor in range(2,n):
    print('{0} entre {1} '.format(n,divisor),end=' ')
    print('es %d con resto %d'%(n//divisor,n%divisor))
