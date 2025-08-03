//Programa: Actividad1_11.cpp
//Propósito: Calcule las características geométricas de un canal trapezoidal. (Área y perímetro de mojado).
//Autor: Adrián Losada Álvarez
//Fecha: 08/10/2021


#include <iostream>
#include <cmath>
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n*Programa que calcula el área y el perímetro de un canal trapezoidal.*\n";

    //Definimos las variables.
    double ancho_inferior, ancho_superior, altura;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a números double.
    {
        //Solicitamos los datos al usuario.
        cout << "\n¿Cuál es el ancho inferior?\n";
        cin >> ancho_inferior;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Cuál es el ancho superior?\n";
        cin >> ancho_superior;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Cuál es la altura?\n";
        cin >> altura;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Comprobamos que los valores introducidos sean positivos y mayores a 0.
        if (ancho_inferior <= 0 || ancho_superior <= 0 || altura <= 0)

            cout << "Error, introduzca valores positivos mayores que 0."; //Mostramos el error.

        else //Si los valores son correctos el programa sigue.

            //Comprobamos los valores dados.
            if (ancho_inferior > ancho_superior)

                cout << "Error, el ancho inferior no puede ser mayor que el ancho superior."; //Mostramos el error.

            else //Si los valores son correctos el programa sigue.
            {
                //Realizamos los cálculos.
                double perimetro = (ancho_inferior) + 2 * (sqrt(pow(((ancho_superior - ancho_inferior) / 2), 2) + pow(altura, 2)));
                double area = ((ancho_superior + ancho_inferior) / 2) * (altura);

                //Mostramos los resultados.
                cout << "El perimetro del canal trapezoidal es: " << perimetro << endl;
                cout << "El área del canal trapezoidal es: " << area << endl;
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