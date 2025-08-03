nota = float(input("Introduzca la nota del examen: "))
if (0<=nota< 5):
    print("Suspenso")
elif (5<=nota< 7):
    print("Aprobado")
elif (7<=nota< 9):
    print("Notable")
elif (9<=nota <= 10):
    print("Sobresaliente")
else:
    print("Nota no válida")
