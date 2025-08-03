//Programa: Actividad2_11b.cpp
//Propósito: b) Realizar un programa en C++ para calcular la función ln(1+x) mediante una serie de Taylor.
//Autor: Adrián Losada Álvarez
//Fecha: 18/10/2021


#include <iostream>
#include <cmath>
using namespace std;
double logaritmo_neperiano (double x, double parada); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa para calcular la función ln(1+x) mediante una serie de Taylor.*\n";

    //Definimos las variables.
    double x, parada;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿Cuál es el valor de X?\n";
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

        if (abs(x) < 1) //Comprobamos que el valor introducido esté dentro del rango del logaritmo.
        {
            //Mostramos el resultado.
            cout << "El valor del logaritmo neperiano por el Teorema de Taylor es: " << logaritmo_neperiano (x, parada) << "\n";
        }

        else //Si no lo está.

            cout << "Error, introduce valores de X dentro del rango del logaritmo neperiano (|x| < 1).";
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
double x, parada, taylor, fraccion;
int n, signo;

//Creamos nuestra función.
double logaritmo_neperiano (double x, double parada)
{
    fraccion = x;
    taylor = 0;
    n = 1;
    signo = 1;

    while (fraccion > parada)
    {
        taylor = taylor + (fraccion * signo);
        fraccion = (pow(x,n) / n);
        n = n + 1;
        signo = signo * (-1);
    }
    
    return (taylor);
}