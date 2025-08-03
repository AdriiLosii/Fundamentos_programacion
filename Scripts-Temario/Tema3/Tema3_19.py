nota = float(input("Introduzca la nota del examen: "))
if nota >= 0 and nota < 5:
    print("Suspenso")
elif nota >= 5 and nota < 7:
    print("Aprobado")
elif (nota >= 7 and nota < 9):
    print("Notable")
elif (nota >= 9) and (nota <= 10):
    print("Sobresaliente")
else:
    print("Nota no válida")