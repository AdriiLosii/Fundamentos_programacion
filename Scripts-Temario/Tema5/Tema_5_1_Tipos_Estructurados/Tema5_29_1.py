n = int(input("Numero de elementos= "))
v = [0] * n # crea lista de n elementos inicializada con 0
w = [0] * n
pescalar = 0 

# ler listas do teclado e calculo
for i in range(n):
  v[i] = float(input("Introduce elemento de v: "))
  w[i] = float(input("Introduce elemento de w: "))
  pescalar = pescalar + v[i] * w[i]
  
print ("Vector v=", v)
print ("Vector w=", w)
print ("Producto escalar=", pescalar)