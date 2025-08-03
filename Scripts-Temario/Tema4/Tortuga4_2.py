# Dibuja un polígono con lados introducidos por teclado
import turtle

def dibuja_poligono(num_lados, lado, rellena):
    """Dibuja un poligono.
        :param num_lados: El número de lados.
        :param lado: Tamaño de lado >100.
        :param rellena: True/False si se quiere relleno.
    """
    
    angulo = 360 / num_lados

    if rellena:
        turtle.begin_fill()

    for i in range(num_lados):
        turtle.forward(lado)
        turtle.right(angulo)

    if rellena:
        turtle.end_fill()

    return

num_lados = int(input("Dame num. lados: "))
lado = int(input("Dame longitud del lado: "))
relleno=int(input(" Lo quieres relleno de color? 1/0 "))
if relleno==1:
    color=input(" Color?? ('white', 'black', 'red', 'blue', 'green', 'cyan', 'magenta', 'yellow', 'pink' , 'orange') ")
    turtle.color("black", color)
    dibuja_poligono(num_lados, lado, True)
else:
    turtle.color("black")
    dibuja_poligono(num_lados, lado, False)
turtle.done()
