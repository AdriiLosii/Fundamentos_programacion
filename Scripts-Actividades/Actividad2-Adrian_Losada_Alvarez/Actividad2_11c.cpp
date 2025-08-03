//Programa: Actividad2_11c.cpp
//Propósito: c) Escribir un programa en C++ que nos dé el valor del exponencial de un número usando el desarrollo en serie de taylor.
//Autor: Adrián Losada Álvarez
//Fecha: 19/10/2021


#include <iostream>
#include <cmath>
using namespace std;
double exponencial (double x, double parada); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que calcula el valor del exponencial de un número mediante una serie de Taylor.*\n";

    //Definimos las variables.
    int x;
    double parada;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿De qué número entero quieres calcular el exponencial?\n";
        cin >> x;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Cuál será el valor de parada/error a cometer?\n";
        cin >> parada;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Mostramos el resultado.
        cout << "El valor del exponencial por el Teorema de Taylor es: " << exponencial (x, parada) << "\n";
    }
    
    //Mostramos los errores de las excepciones.
    catch (...)
    {
        cout << "\nError, introduzca valores válidos.\n" << endl;
    }

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Definimos las variables de la función.
double taylor, factorial, fact, divisor, parada, fraccion, x , n;

//Creamos nuestra función.
double exponencial (double x, double parada)
{
    taylor = 0;
    fraccion = 1;
    divisor = 0;
    fact = 0;
    factorial = 1;
    n = 1;

    while (abs(fraccion) > parada)
    {
        taylor = taylor + fraccion;
        divisor = divisor + 1;
            while (fact != divisor)
            {
                fact = fact + 1;
                factorial = factorial * fact;
            }
        fraccion = (pow(x,n) / factorial);
        n = n + 1;
    }

    return (taylor);
}