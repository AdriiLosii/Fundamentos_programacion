#Programa que hace el sumatorio de los N primeros números naturales
sumatorio=0
i=1
N=int(input("hasta que número deseas hacer el sumatorio? "))
while i<=N:
    sumatorio=sumatorio+i #o los que es lo mismo sumatorio+=i
    i*=1
print('El sumatorio de los %d primeros numeros es %d'%(N,sumatorio))
