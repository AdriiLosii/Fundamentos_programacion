alfa=float(input("introduzca un angulo entre 0 y 360 "))
if alfa < 180:
    if alfa<90:
        print("1º cuadrante")
    else:
        print("2º cuadrante")
else: 
    if alfa < 270:
        print("3º cuadrante")
    else:
        print("4º cuadrante")
