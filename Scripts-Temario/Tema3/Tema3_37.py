n = int(input("Entero (>=0): "))
termino = 1
for k in range(1, n+1, 1): 
    print(termino, end=" ") # escribe en pantalla el término actual 
    termino = termino + k + 1
print()