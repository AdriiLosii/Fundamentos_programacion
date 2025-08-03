# Dibuja una escalera
import turtle
import time

# Escalera de siete escalones

for i in range(7):
    turtle.forward(30)
    turtle.left(90)
    turtle.forward(25)
    turtle.right(90)
    turtle.forward(30)

time.sleep(2)
turtle.done()
