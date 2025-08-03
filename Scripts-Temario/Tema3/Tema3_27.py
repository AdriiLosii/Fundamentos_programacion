#Programa que hace el sumatorio de los N primeros numeros naturales

sumatorio=0

N=int(input("desde que numero deseas hacer el sumatorio? "))
i=N
M=int(input("\nhasta que numero deseas hacer el sumatorio? "))
while i<=M:
    sumatorio=sumatorio+i #o los que es lo mismo sumatorio+=i
    i+=1
print('\nEl sumatorio de los numero comprendidos entre {0} y {1} es {2}'.format(N,M,sumatorio))
