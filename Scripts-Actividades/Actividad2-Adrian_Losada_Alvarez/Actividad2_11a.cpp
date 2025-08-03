//Programa: Actividad2_11a.cpp
//Propósito: a) Realizar un programa en C++ para calcular a función seno(x) y cos(x) mediante una serie de Taylor
//Autor: Adrián Losada Álvarez
//Fecha: 18/10/2021


#include <iostream>
#include <cmath>
#define PI 3.141592
using namespace std;
double seno (double x, double parada); //Importamos nuestra función.
double coseno (double x, double parada); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa para calcular la función seno(x) y cos(x) mediante una serie de Taylor.*\n";

    //Definimos las variables.
    int x;
    double parada;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿Cuál es el valor del ángulo (x)?\n";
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

        //Comprobamos los datos introducidos.
        if (x < 0)

            cout << "Error, introduzca valores positivos para el ángulo."; //Mostramos el error.

        else

            if (parada <= 0)

                cout << "Error, el valor de parada debe ser un número mayor que 0."; //Mostramos el error.

            else // Si los datos son correctos.
            {
                //Mostramos el resultado.
                cout << "\nEl valor del seno por el Teorema de Taylor es: " << seno (x, parada) << "\n";
                cout << "\nEl valor del coseno por el Teorema de Taylor es: " << coseno (x, parada) << "\n";
            }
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

//Definimos las variables de las funciones.
int x, n, signo, divisor, i, factorial;
double parada, taylor, fraccion;

//Creamos nuestras funciones.
//Seno:
double seno (double x, double parada)
{
    x = (x * PI) / 180;
    fraccion = x;
    n = 1;
    taylor = 0;
    signo = 1;
    divisor = 1;
    i = 0;
    factorial = 1;

    while (fraccion > parada)
    {
        taylor = taylor + (fraccion * signo);
        divisor = divisor + 2;
        while (i != divisor)
        {
            i = i + 1;
            factorial = factorial * i;
        }
        fraccion = pow(x,(2 * n + 1)) / factorial;
        n = n + 1;
        signo = signo * (-1);
    }

    return (taylor);
}

//Coseno:
double coseno (double x, double parada)
{
    x = (x * PI) / 180;
    taylor = 0;
    fraccion = 1; //Le damos el valor 1 inicialmente porque cuando n = 0, el primer término siempre es igual a 1 (Empezamos el bucle en n=1).
    n = 1;
    signo = 1;
    divisor = 0;
    i = 1;
    factorial = 1;

    while (fraccion > parada)
    {
        taylor = taylor + (fraccion * signo);
        divisor = divisor + 2;
        while (i != divisor)
        {
            i = i + 1;
            factorial = factorial * i;
        }
        fraccion = pow(x, (2 * n)) / factorial;
        n = n + 1;
        signo = signo * (-1);
    }

    return (taylor);
}