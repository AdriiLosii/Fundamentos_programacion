//Programa: Actividad2_31.cpp
//Propósito: Diseñar un programa para calcular la suma de los 100 primeros términos de la sucesión.
//Autor: Adrián Losada Álvarez
//Fecha: 19/10/2021


#include <iostream>
#include <cmath>
using namespace std;
double sum (); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que realiza el sumatorio de la sucesión: (-1)^n * ((n² - 1)/(2*n + 1))*\n";

    //Mostramos el resultado.
    cout << "\nEl resultado del sumatorio es: " << sum () << "\n";

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Definimos las variables de la función.
int n;
double fraccion, sumatorio;

//Creamos nuestra función.
double sum ()
{
    n = 0;
    sumatorio = 0;

    while (n <= 100)
    {
        fraccion = pow((-1),n) * ((pow(n,2) - 1) / (2 * n + 1));
        sumatorio = sumatorio + fraccion;
        n = n + 1;
    }

    return (sumatorio);
}