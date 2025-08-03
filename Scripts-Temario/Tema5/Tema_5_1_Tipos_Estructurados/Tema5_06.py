elemento=8
lista=[1,4,5,1,3,8]
i=0

pertenece=False
while not (pertenece) and i<len(lista):
    if elemento==lista[i]:
        pertenece=True
    i+=1

if pertenece:
    print('Pertenece')
else:
    print('No Pertenece')
        
