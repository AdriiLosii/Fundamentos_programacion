//Programa: Actividad1_15.cpp
/*
    Propósito:
    Hacer un programa para calcular la probabilidad en la distribución binomial de que al lanzar un dado n veces, 
    se obtenga como resultado k veces el número 6, donde n es el número de tiradas del dado y k es el número de seises que se quieren obtener.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 11/10/2021


#include <iostream>
#include <cmath>
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n*Programa que calcula la probabilidad de que salga el número 6 las veces indicadas dado un número de tiradas.*\n";

    //Definimos las variables.
    int n, k, x, factx, fact1, y, facty, fact2, z, factz, fact3;
    double fact_n, fact_k, fact_nk, probabilidad, porcentaje;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a números double.
    {
        //Solicitamos los datos.
        cout << "\n¿Cuántas veces quiere tirar el dado?\n";
        cin >> n;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Cuántas veces quiere que salga un 6?\n";
        cin >> k;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }
        
        if (n < 0 or k < 0) //Comprobamos que los datos introducidos por el usuario sean válidos.

            cout << "Error, los valores introducidos deben de ser positivos."; //Mostramos el error.

        else //Si los datos son correctos, el programa sigue.
        {
            if (n < k) //Comprobamos que el número de tiradas sea mayor o igual que las veces que sale el número seis.
            
                cout << "El número de tiradas debe de ser mayor o igual que el número de veces que sale el número 6."; //Mostramos el error.

            else //Si los datos son correctos, el programa sigue.
            {
                /*
                Realizamos los cálculos.
                Si las tiradas (n) o las veces que se cree que va a salir el 6 (k) son == 0, su factorial pasa a ser automáticamente = 0,
                mientras que si es != 0, se genera un bucle para calcular el factorial del número introducido.
                */
                if (n==0)

                    fact_n = 1;

                else
                {
                    x = 1;
                    factx = 0;
                    fact_n = 1;

                    while (fact1 != n)
                    {
                        fact1 = factx + x;
                        x = x + 1;
                        fact_n = fact_n * fact1;
                    }
                }

                if (k==0)

                    fact_k = 1;

                else
                {
                    y = 1;
                    facty = 0;
                    fact_k = 1;

                    while (fact2 != k)
                    {
                        fact2 = facty + y;
                        y = y + 1;
                        fact_k = fact_k * fact2;
                    }
                }

                if ((n-k)==0)

                    fact_nk = 1;

                else
                {
                    z = 1;
                    factz = 0;
                    fact_nk = 1;

                    while (fact3 != (n-k))
                    {
                        fact3 = factz + z;
                        z = z + 1;
                        fact_nk = fact_nk * fact3;
                    }
                }

                //Realizamos los cálculos.
                probabilidad = ((fact_n / (fact_k * fact_nk)) * (pow((1/6.0),k)) * (pow((5/6.0),(n-k))));
                porcentaje = probabilidad * 100;

                //Mostramos el resultado.
                cout << "La probabilidad de que toque el número 6 " << k << " vez/veces tirando el dado " << n << " vez/veces es de: " << porcentaje << " %.";
                
            }
        }
    }

    //Mostramos los errores de las excepciones.
    catch(...)
    {
        cout << "\nError, introduzca valores válidos." << endl;
    }

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}