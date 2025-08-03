# Suma y calcula la media de valores separados por comas 
t = input("Dame valores enteros separados por comas: ")
valores = str.split(t,',')
suma_acumulada=0

for x in valores:
    suma_acumulada += int(x)
    print(x,end='+')
print("0 =", suma_acumulada)
print("Media:", suma_acumulada//len(valores))
    