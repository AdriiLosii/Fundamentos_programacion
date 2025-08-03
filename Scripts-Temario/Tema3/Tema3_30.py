edad = -1 # Inicializamoc con un valor invalido
while edad <= 0:
    try:
        edad = int(input('Introduce tu edad en años: '))
        if edad <= 0:
            print( 'Tu edad ha de ser positiva' )
    except (ValueError, EOFError):
        print( 'Respuesta invalida' )