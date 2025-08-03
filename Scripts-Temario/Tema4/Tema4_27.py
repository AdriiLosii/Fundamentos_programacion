def lee_entero_positivo(texto):
    numero=int(input(texto))
    while numero<0:
        print('Has cometido un error: El numero ha de ser positivo')
        numero=int(input(texto))
    return numero

a=lee_entero_positivo('Dame un entero positivo: ')
b=lee_entero_positivo('Dame otro entero positivo: ')
c=lee_entero_positivo('Y por último, dame otro entero positivo: ')
