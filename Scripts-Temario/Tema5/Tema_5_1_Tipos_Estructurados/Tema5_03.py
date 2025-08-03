from time import * 
n = int(input("Numero iteraciones: "))
#version 1 -----------------------------------------
inicio = process_time() 
x=[] 
i=0
while i < n:
  x=x + [i*i]
  i=i+1
fin = process_time()  
print ("version 1: tiempo: %f" % (fin - inicio))
#version 2 -----------------------------------------
inicio = process_time() 
x=[] 
i=0
while i < n:
  x.append(i*i)
  i=i+1
fin = process_time()  
print ("version 2: tiempo: %f" % (fin - inicio))
#version 3 -----------------------------------------
inicio = process_time() 
x=[0]*n 
i=0
while i < n:
  x[i]=i*i
  i=i+1
fin = process_time()  
print ("version 3: tiempo: %f" % (fin - inicio))
#version 4 -----------------------------------------
inicio = process_time() 
x=[0]*n
for i in range(n):
  x[i]=i*i
fin = process_time()  
print ("version 4: tiempo: %f" % (fin - inicio))