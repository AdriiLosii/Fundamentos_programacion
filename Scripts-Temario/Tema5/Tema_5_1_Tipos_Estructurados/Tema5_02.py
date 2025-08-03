def inversion(cadena):
    cadena_inv=''
    for caracter in cadena:
        cadena_inv=caracter+cadena_inv
    return cadena_inv

cadena=input('Introduce una frase: ')
print('La frase %s \ninvertida es \"%s \"'%(cadena,inversion(cadena)))
