semana=["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
cadena=""
ultimo_indice = len(semana) - 1
for i in range(len(semana)):
    cadena = cadena + semana[i]
    if i != ultimo_indice:
        cadena = cadena + ", "
print(cadena)
