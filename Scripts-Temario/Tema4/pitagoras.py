# Módulo de funciones trigonométricas
# Basadas en el teorema de pitágoras
import math

def calcula_hipotenusa(c1, c2):
    return math.sqrt((c1 ** 2) + (c2 ** 2))

def calcula_distancia_euclidea(x1, y1, x2, y2):
    distancia_x = math.sqrt((x1 - x2)**2)
    distancia_y = math.sqrt((y1 - y2)**2)
    
    return calcula_hipotenusa(distancia_x, distancia_y)

if __name__=="__main__":
    print("Pitagoras para 3, 4:", calcula_hipotenusa(3, 4))
    print("Distancia de (3,4) a origen:",calcula_distancia_euclidea(0,0,3,4))
          
