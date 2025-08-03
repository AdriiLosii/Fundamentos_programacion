n = int(input("Entero (>=0): "))
termino = 1
for cantidad in range(2, n+2, 1): 
    print(termino, end=" ") # escribe en pantalla el término actual 
    termino = termino + cantidad
print()