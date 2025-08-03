//Programa: Actividad2_34.cpp
//Propósito: Hacer un programa para encontrar un cero para la función f(x) = x² - 2x -2 en [0.5 , 3.5].
//Autor: Adrián Losada Álvarez
//Fecha: 19/10/2021


#include <iostream>
#include <cmath>
using namespace std;
void bolzano (); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que encuentra un cero en la funcion f(x) = x² - 2x -2 en [0.5 , 3.5].*\n";

    //Llamamos a la función.
    bolzano ();

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Definimos las variables de nuestra función.
double a, b, rango, y, y_a, y_b, mitad, cero;

//Creamos nuestra función.
void bolzano ()
{
    //Realizamos los cálculos.
    a = 0.5;
    b = 3.5;
    y = 1; //Le damos el valor 1 para que entre en el bucle.

    while (y != 0)
    {
        mitad = (((b - a) / 2.0) + a);
        y = pow(mitad, 2) - (2 * mitad) - 2;
        y_a = pow(a, 2) - (2 * a) - 2;
        y_b = pow(b, 2) - (2 * b) - 2;

        if (y_a < y_b) //Miramos si es creciente.
        {
            if (y < 0) //Si la curva de la función en el nuevo punto medio del intervalo está por debajo del eje de abscisas.

                a = mitad; //Le damos el valor del punto medio a el extremo a.

            else //Si la curva de la función en el nuevo punto medio del intervalo está por encima del eje de abscisas.

                b = mitad; //Le damos el valor del punto medio a el extremo b.


        }
        else //Si no es creciente, es decreciente.
        {
            if (y > 0) //Si la curva de la función en el nuevo punto medio del intervalo está por encima del eje de abscisas.

                a = mitad; //Le damos el valor del punto medio a el extremo a.

            else //Si la curva de la función en el nuevo punto medio del intervalo está por debajo del eje de abscisas.

                b = mitad; //Le damos el valor del punto medio a el extremo b.

        }
    }

    //Mostramos el resultado.
    cout << "\nLa función tiene el valor f(x) = 0 en x = " << mitad << "\n";
}