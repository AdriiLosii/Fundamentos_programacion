contador={}

print('Vete introduciendo lineas de texto (Una linea vacía para terminar)')
linea=input('Linea: ')
while linea!='':
    palabras = linea.split()
    for palabra in palabras:
        if palabra in contador:
            contador[palabra]+=1
        else:
            contador[palabra]=1
    linea=input('Linea: ')

palabras=list(contador.keys())

palabras.sort()

print('Se han encontrado las siguientes palabras: ')
for palabra in palabras:
    print('{0} ({1})'.format(palabra,contador[palabra]))
    
