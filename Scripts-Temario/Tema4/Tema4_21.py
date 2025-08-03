# Calcula la hipotenusa
import pitagoras

Cl = float(input("Dame el tamaño del primer Cateto: "))
C2 = float(input("Dame el tamaño del segundo Cateto: "))

print("Para los Catetos ", Cl, ' y ', C2, " la hipotenusa es: ",
      pitagoras.calcula_hipotenusa(Cl, C2))
