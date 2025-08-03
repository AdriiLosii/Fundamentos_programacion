def contar_palabras(cadena):
    contador=0
    es_blanco=True
    for i in range(len(cadena)):
        if es_blanco and cadena[i]!=' ':
            contador+=1
        es_blanco=cadena[i]==' '
    return contador

cadena=input('Introduce una frase: ')
print('La frase \"%s\" tiene %d palabras\n\n'%(cadena,contar_palabras(cadena)))

print('La frase {0} tiene {1} palabras'.format(cadena,contar_palabras(cadena)))