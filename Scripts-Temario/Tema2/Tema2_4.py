# Programa: Tema2_4.py
# Propósito: Calcula el perímetro y el área de un rectángulo a partir de su altura y anchura.
# Autor: Efrén Arias
# Fecha: 1/5/2018

# Petición de los datos (en metros)
altura=float(input("Dame la altura del rectángulo (en metros) "))
anchura=float(input("Dame la anchura del rectángulo (en metros) "))

# Cálculo del área y del perímetro
area= altura * anchura
perimetro= 2*altura + 2*anchura

# Impresión de resultados por pantalla
print("El área del rectángulo de anchura ",anchura," y altura ",altura," es ",area)
print("El perímetro del rectángulo de anchura ",anchura," y altura ",altura," es ",perimetro)
