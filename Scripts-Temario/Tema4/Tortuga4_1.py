#Dibuja dos cuadrados
import turtle
import time

def dibuja_cuadrado(lado):
    """Dibuja un cuadrado.

    :param lado: El tamaño del lado.
    """
    
    turtle.forward(lado)
    turtle.right(90)
    turtle.forward(lado)
    turtle.right(90)
    turtle.forward(lado) 
    turtle.right(90)
    turtle.forward(lado)

dibuja_cuadrado(100)
turtle.up()
turtle.forward(100)
turtle.down()
dibuja_cuadrado(100) 
time.sleep(2)
turtle.done()
