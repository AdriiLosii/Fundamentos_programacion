semana=["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
cadena="" # Inicialmente vacía
ultimo_indice = len(semana) - 1
print('Lo escribe como una lista ')
print(semana)
for i in range(ultimo_indice):
    cadena = cadena + semana[i] + ", " # Añadir dato con su coma
# Ahora añadir el ultimo elemento
cadena = cadena + semana[ultimo_indice] # sin coma detrás
print(cadena)

