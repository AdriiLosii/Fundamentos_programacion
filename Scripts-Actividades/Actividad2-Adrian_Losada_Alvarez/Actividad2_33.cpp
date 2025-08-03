//Programa: Actividad2_33.cpp
//Propósito: Implementar un programa de integración numérica que aproxime el valor de la integral de x².
//Autor: Adrián Losada Álvarez
//Fecha: 19/10/2021


#include <iostream>
#include <cmath>
using namespace std;
void integral_ab (double a, double b, double n); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que calcula la integral definida entre a y b de x².*\n";

    //Definimos las variables.
    double a, b, n;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿Cuál es el valor del límite a?\n";
        cin >> a;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "\n¿Cuál es el valor del límite b?\n";
        cin >> b;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "\n¿Cuál es el número de rectángulos?\n";
        cin >> n;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        if (a > b) //Comprobamos que los datos introducidos sean válidos.

            cout << "\nError, el límite a no puede superar al límite b.\n"; //Mostramos el error.

        else if (n < 0) //Valor no válido para N.

            cout << "\nError, introduzca un número positivo para el número de rectángulos.\n"; //Mostramos el error

        else
        {
            //Llamamos a la función.
            integral_ab (a, b, n);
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

//Definimos las variables de la función.
double a, b, n, integral, delta, i;

//Creamos nuestra función.
void integral_ab (double a, double b, double n)
{
    if (a == b) //Si a == b el valor de la integral siempre va a ser 0.

        cout << "\nEl valor de la integral es 0.\n"; //Mostramos la respuesta.

    else if (n == 0) //Si n == 0 la integral será 0.

        cout << "\nEl valor de la integral es 0.\n"; //Mostramos la respuesta.

    else //Realizamos los cálculos.
    {
        delta = ((b - a) / n);
        integral = 0;
        i = 0;

        while (i <= n)
        {
            integral = integral + delta * pow((a + i * delta), 2);
            i = i + 1;
        }

        //Mostramos los resultados.
        cout << "\nEl resultado de la integral es (aproximadamente): " << integral << "\n";
    }
}