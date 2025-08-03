#Se piden los operandos a y b, y el operador 
  
a=float(input("Introducir el primer operando a: ")) 

op=input("Introducir el operador (+,-,x,/) ")

b=float(input("Introducir el segundo operando. "))

#Se realiza la operación aritmética, usando solamente sentencias if-else

if op=='+':
      print("El resultado de hacer a + b es: {0}+{1}={2}".format(a,b,a+b)) 
elif op=='-':
      print("El resultado de hacer a - b es: {0}-{1}={2}".format(a,b,a-b))
elif op == 'x':
      print("El resultado de hacer a x b es: {0}x{1}={2}".format(a,b,a*b))
elif op == '/':
    if b!=0:
      print("El resultado de hacer a / b es: {0}/{1}={2}".format(a,b,a/b))
    else:
      #   #b==0
      print(" no se puede dividir por 0 ") 
else:
     print("Error en el operador")