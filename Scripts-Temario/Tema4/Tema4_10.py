def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("division por cero!")
    except TypeError:
        print( 'Valor de division invalido' )
    else:
        print("el resultado es", result)
    finally:
        print("Ejecutando la clausula finally")

divide(2, 1)
input() #para que se pare la ejecucion
divide(2, 0)
input() #para que se pare la ejecucion
divide("2", "1")