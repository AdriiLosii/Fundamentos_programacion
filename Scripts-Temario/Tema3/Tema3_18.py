print("Programa para la calcular en que cuadrante esta un determinado grado")

from math import floor
#pedimos los valores
grados=float(input('Dame el angulo (en grados) '))

cuadrante = floor(grados)%360//90  # resultado 0,1,2 o 3
#print(cuadrante)
if cuadrante<2:
    if cuadrante==0: 
        print('El angulo ', grados, ' está en el primer cuadrante')
    else: 
        print('El angulo ', grados, ' está en el segundo cuadrante')
else:
    if cuadrante==2: 
        print('El angulo ', grados, ' está en el tercer cuadrante')
    else: 
        print('El angulo ', grados, ' está en el cuarto cuadrante')
