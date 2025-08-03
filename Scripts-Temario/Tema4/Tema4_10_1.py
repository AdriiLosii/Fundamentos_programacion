def divide(x, y):
    try:
        return (x / y)
    except ZeroDivisionError:
        return ("division por cero!")
    except TypeError:
        return ( 'Valor de division invalido' )


print(divide(2, 1))
input("Enter para seguir") #para que se pare la ejecucion
print(divide(2, 0))
input("Enter para seguir") #para que se pare la ejecucion
print(divide('2', '1'))