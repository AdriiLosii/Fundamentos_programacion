import math
import sys
try:
    resultado= math.factorial(4.8)
except:
    print("Ha ocurrido algo imprevisto.", sys.exc_info()[0])
else:
    print("El factorial es", resultado)
