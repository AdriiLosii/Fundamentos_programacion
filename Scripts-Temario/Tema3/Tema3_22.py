#programa que a partir del radio de una circunferencia calcula su diámetro, perímetro o área.
from math import pi
radio=float(input('Dame el radio de un circulo: '))

#Menu
print('\tEscoge una opción: ')
print('\t\ta)Calcular el diámetro. ')
print('\t\tb)Calcular el perímetro. ')
print('\t\tc)Calcular el área. ')

opcion=str.lower(input('\tTeclea a, b o c y pulsa return: '))
#Todos los menús de usuario los realizaremos de esta forma: mostramos las opciones posibles y leemos la respuesta del usuario

if opcion=="a":
    diametro=2*radio
    print('El diámetro es %8.3f'%diametro)
elif opcion=='b':
    perimetro=2*pi*radio
    print('El perímetro es %5.2f' %(perimetro))
elif opcion=='c':
    area=pi*radio**2
    print('El área es %5.2f' %(area))
else:
    print('Error en la opcion. Tienes que teclear a, b o c')
    print('Tu has tecleado %s'%opcion)
