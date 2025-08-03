import turtle
import time
def arbol(tam, prof, grueso):
    """Dibuja un árbol fractal.

        :param tam: El tamaño de la rama.
        :param prof: El número de ramas desde el tronco a hoja.
        :param grueso: El ancho de cada rama.
    """

    def arbol_fractal(tam, prof, grueso):
        if prof > 2:
            turtle.width(grueso)
            turtle.forward(tam)
            turtle.left(45)
            arbol_fractal(tam*2/3,prof-1,grueso/2)
            turtle.right(90)
            arbol_fractal(tam*2/3,prof-1,grueso/2)
            turtle.left(45)
            turtle.back(tam)
        return

    turtle.setheading(90)
    turtle.color("green")
    arbol_fractal(tam, prof, grueso)

arbol(120, 10, 10)
time.sleep(20)
turtle.done()
