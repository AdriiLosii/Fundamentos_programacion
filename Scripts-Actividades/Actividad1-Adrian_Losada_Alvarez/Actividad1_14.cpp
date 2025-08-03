//Programa: Actividad1_14.cpp
//Propósito: Haz un programa que calcule la fuerza de atracción de las masas de dos cuerpos dada una distancia d.
//Autor: Adrián Losada Álvarez
//Fecha: 10/10/2021


#include <iostream>
#include <cmath>
using namespace std;
int main()
{
    //Definimos las variables y las constantes.
    double masa1, masa2, distancia, F;
    const double G = 6.673*pow(10,-8);

    //Enunciado.
    cout << "\n*Programa que calcula la fuerza de atracción de dos cuerpos a una distancia dada.*\n";

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a números double.
    {
        //Solicitamos los datos.
        cout << "\n¿Qué masa tiene el cuerpo 1? (En gramos).\n";
        cin >> masa1;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout <<"¿Qué masa tiene el cuerpo 2? (En gramos).\n";
        cin >> masa2;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout <<"¿Qué distancia separa los cuerpos? (En centímetros)\n";
        cin >> distancia;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        if (masa1 <= 0 or masa2 <= 0) //Comprobamos los datos introducidos por el usuario.

            cout << "Error, los valores de las masas deben ser positivos y mayores que cero."; //Mostramos el error.

        else //Si los datos son correctos, el programa sigue.

            if (distancia == 0) //Comprobamos el valor dado para la distancia (Evitamos una división por 0).

                cout << "Error, la distancia debe de ser distinta a 0."; //Mostramos el error.

            else //Si los datos son correctos, el programa sigue.
            {
                //Cálculos.
                F = ((G * masa1 * masa2) / pow((abs(distancia)),2));

                //Mostramos el resultado.
                cout << "La fuerza de atracción que actúa sobre los dos cuerpos separados por una distancia de " << abs(distancia) << " centímetros es de " << F << " (g*m)/s².";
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