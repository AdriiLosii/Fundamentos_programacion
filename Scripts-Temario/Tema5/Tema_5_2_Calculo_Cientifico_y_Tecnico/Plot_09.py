import numpy as np
import matplotlib.pyplot as plt
# Leo la imagen png a array de numpy
img = plt.imread("la_palma.png")

# imagen en color, tres bandas
plt.imshow(img)
plt.show()

# Tomo la banda R
R = img[:, :, 0]
plt.imshow(R, cmap=plt.gray())


# Hacemos un zoom y escojemos la zona de interes
# xlim e ylim necesitan enteros
xlim0, xlim1 = np.array(plt.xlim(), dtype=int)
ylim0, ylim1 = np.array(plt.ylim(), dtype=int)

print(ylim0, ylim1)
# (328, 192)

# Hago una selección basada en los límites actuales de la grafica
# Atencion!: Hay que fijarse que Y es la primera dimension (primer eje) y por
# eso va de primero y ademas el origen está arriba a la izquierda, por lo
# que hay que poner poner primero el segundo limite ylim1
seleccion = R[ylim1:ylim0, xlim0:xlim1]

# Quito los ejes
plt.axis('off')

# Muestro la grafica con barra de color
plt.imshow(seleccion, cmap=plt.jet())
cb = plt.colorbar()
plt.show()
# Limpio la figura
plt.clf()

# Muestro la imagen en gris y creo contornos
# con mapa de color jet()
plt.imshow(seleccion, cmap=plt.gray())
plt.contour(seleccion, levels=np.arange(0,1,0.2), colors=plt.jet())
plt.show()