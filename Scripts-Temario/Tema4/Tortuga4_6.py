# Dibuja un donut
# Tortuga, bucles

import turtle

def dibuja_donut(r):
    """Dibuja una especie de donut en pantalla.
        :param: r El radio de las circunferencias.
    """
    for i in range(36):
        turtle.right(10)
        turtle.forward(10)
        turtle.circle(r)

    return

if __name__ == "__main__":
    import time
    import random

    random.seed()
    turtle.reset()
    turtle.speed(50)
    
    dibuja_donut(random.randint(20, 100))
    
    time.sleep(2)
    turtle.done()
