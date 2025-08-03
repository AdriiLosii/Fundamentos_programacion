try:
    x = 30
    #y = int("a")
    y = 0
    # y=65
    result = x / y
except ZeroDivisionError:
    print("¡División por cero!")
except NameError:
    print("¡Variable no existe!")
except ValueError:
    print("¡Error en asignación!")
except:
    print("Error")
else:
    print(result)
finally:
    print("ejecutando la clausula finally")
