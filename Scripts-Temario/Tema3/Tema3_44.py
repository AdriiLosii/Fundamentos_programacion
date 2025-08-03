# Tema3_34. Usando un for
n = int(input ("Introduce número de elementos: "))
media = 0.0
producto = 1.0
for i in range(0,n,1):
   xi = float(input("Introduce elemento: ")) 
   media = media + xi 
   producto = producto * xi 
media = media / n
print ("Media=", media)
print ("Producto=", producto)
