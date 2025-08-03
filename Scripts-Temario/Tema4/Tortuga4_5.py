# Tortuga, funciones, bucles
import turtle

def dibuja_poligono(num_lados, longitud_lado):
    """Dibuja una figura regular con la tortuga
    
        :param num_lados: El num. de lados de la figura.
        :param longitud_lado: La longitud de cada lado.
    """
    angulo = 360 / num_lados

    for _ in range(num_lados):
        turtle.forward(longitud_lado)
        turtle.left(angulo)

    return

help(dibuja_poligono)
if __name__ == "__main__":
    turtle.up()
    turtle.goto(-75, -100)
    turtle.down()
    turtle.setheading(0)
    for i in range(3, 12):
        dibuja_poligono(i, 200 - (i * 10))
    turtle.done()
