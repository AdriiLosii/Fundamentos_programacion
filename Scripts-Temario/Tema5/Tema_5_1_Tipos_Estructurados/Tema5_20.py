
def cociente_y_resto(a, b):
    """Dados dos enteros, a y b, la función retorna una lista
    cuyo primer elemento es el cociente entero a/b y cuyo segundo
    elemento es el resto de dicha división.
    """
    cociente=a//b
    resto=a %b
    return [cociente, resto]

#Podríamos haber escrito la función
#def cociente_y_resto(a, b):
#    return [a//b, a%b]

# Probemos la función con un par de números que nos dé el usuario
numero1=int(input("Dame un entero: "))
numero2=int(input("Dame otro: "))
resultado=cociente_y_resto(numero1, numero2)
print ("El cociente es %d y el resto %d" %(resultado[0], resultado[1]))