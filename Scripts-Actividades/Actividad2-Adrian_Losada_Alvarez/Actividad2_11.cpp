//Programa: Actividad2_11.cpp
/*
Propósito:
    a) Realizar un programa en C++ para calcular a función seno(x) y cos(x) mediante una serie de Taylor.
    b) Realizar un programa en C++ para calcular la función ln(1+x) mediante una serie de Taylor.
    c) Escribir un programa en C++ que nos dé el valor del exponencial de un número usando el desarrollo en serie de taylor.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 18/10/2021


#include <iostream>
#include <cmath>
#define PI 3.141592
using namespace std;
void seno (double x, double parada); //Importamos nuestra función.
void coseno (double x, double parada); //Importamos nuestra función.
void logaritmo_neperiano (double x, double parada); //Importamos nuestra función.
void exponencial (double x, double parada); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa para calcular la función seno(x), cos(x), ln(1+x) o exponencial de un número mediante una serie de Taylor.*\n";

    //Definimos las variables.
    char opcion;
    double x, parada;

    //Preguntamos que operación quiere realizar.
    cout << "\nQué operación quiere realizar? (Introduzca: a, b, c, d)\n";
    cout << "a) sen(x)\n";
    cout << "b) cos(x)\n";
    cout << "c) ln(1+x)\n";
    cout << "d) e^(x)\n";
    cin >> opcion;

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

        //Utilizamos switch para realizar l a operación escogida.
        switch (opcion)
        {
            case 'a':

                seno(x, parada);
                break;
            
            case 'b':

                coseno(x, parada);
                break;

            case 'c':

                logaritmo_neperiano(x, parada);
                break;

            case 'd':

                exponencial(x, parada);
                break;
            
            default:

                cout << "\nPor favor, escriba una opción válida.\n";

        }
    }

    //Mostramos los errores de las excepciones.
    catch (...)
    {
        cout << "\nError, introduzca valores válidos." << endl;
    }

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Definimos las variables de las funciones.
double n, i, taylor, fraccion, signo, divisor, factorial, fact;

//Creamos la función del seno.
void seno (double x, double parada)
{
    //Enunciado.
    cout << "\n*Programa para calcular la función seno(x) mediante una serie de Taylor.*\n";

    //Comprobamos los datos introducidos.
    if (x < 0)

        cout << "Error, introduzca valores positivos para el ángulo."; //Mostramos el error.

    else
    {
        if (parada <= 0)

            cout << "Error, el valor de parada debe ser un número mayor que 0."; //Mostramos el error.

        else // Si los datos son correctos.
        {
            //Realizamos las operaciones.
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
                
            //Mostramos el resultado.
            cout << "\nEl valor del seno por el Teorema de Taylor es: " << taylor << "\n";
        }
    }
}

//Creamos la función del coseno.
void coseno (double x, double parada)
{
    //Enunciado.
    cout << "\n*Programa para calcular la función cos(x) mediante una serie de Taylor.*\n";

    //Comprobamos los datos introducidos.
    if (x < 0)

        cout << "Error, introduzca valores positivos para el ángulo."; //Mostramos el error.

    else

        if (parada <= 0)

            cout << "Error, el valor de parada debe ser un número mayor que 0."; //Mostramos el error.

        else // Si los datos son correctos.
        {
            //Realizamos las operaciones.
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

            //Mostramos el resultado.
            cout << "\nEl valor del coseno por el Teorema de Taylor es: " << taylor << "\n";
        }
}

//Creamos la función del logaritmo neperiano.
void logaritmo_neperiano (double x, double parada)
{
    //Enunciado.
    cout << "\n*Programa para calcular la función ln(1+x) mediante una serie de Taylor.*\n";

    if (abs(x) < 1) //Comprobamos que el valor introducido esté dentro del rango del logaritmo.
    {
        //Realizamos las operaciones.
        x = abs(x);
        fraccion = x;
        taylor = 0;
        n = 1;
        signo = 1;

        while (fraccion > parada)
        {
            fraccion = (pow(x,n) / n);
            taylor = taylor + (fraccion * signo);
            n = n + 1;
            signo = signo * (-1);
        }

        //Mostramos el resultado.
        cout << "\nEl valor del logaritmo neperiano por el Teorema de Taylor es: " << taylor << "\n";
    }

    else //Si no lo está.

        cout << "Error, introduce valores de X dentro del rango del logaritmo neperiano (|x| < 1).";
}


//Creamos la función del exponencial.
void exponencial (double x, double parada)
{
    //Enunciado.
    cout << "\n*Programa que calcula el valor del exponencial de un número mediante una serie de Taylor.*\n";

    //Realizamos las operaciones.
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

    //Mostramos el resultado.
    cout << "\nEl valor del exponencial por el Teorema de Taylor es: " << taylor << "\n";
}