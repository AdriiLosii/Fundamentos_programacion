def contar_palabras(cadena):
    contador=0
    es_blanco=True
    for letra in cadena:
        if es_blanco and letra!=' ':
            contador+=1
        es_blanco=(letra==' ')
    return contador

cadena=input('Introduce una frase: ')
print('La frase \"%s\" tiene %d palabras\n\n'%(cadena,contar_palabras(cadena)))

print('La frase {0} tiene {1} palabras'.format(cadena,contar_palabras(cadena)))