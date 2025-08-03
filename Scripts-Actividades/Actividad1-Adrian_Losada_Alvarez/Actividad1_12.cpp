//Programa: Actividad1_12.cpp
//Propósito: Haga un programa que lea un número real y escriba la parte decimal de ese número.
//Autor: Adrián Losada Álvarez
//Fecha: 10/10/2021


#include <iostream>
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n*Programa que escribe la parte decimal de un número dado.*\n";

    //Definimos las variables.
    double x, resultado;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a números double.
    {
        //Petición de datos.
        cout << "\nIntroduzca un número decimal: ";
        cin >> x;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Realizamos los cálculos.
        double resultado = (x - int(x));

        //Mostramos el resultado.
        cout << "La parte decimal de "<< x <<" es: "<< resultado <<".\n";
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