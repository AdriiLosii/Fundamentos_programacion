//Programa: Actividad2_05.cpp
//Propósito: Realiza un programa que reciba un año como entrada e indique si es bisiesto o no.
//Autor: Adrián Losada Álvarez
//Fecha: 16/10/2021


#include <iostream>
using namespace std;
bool bisiesto (int&); //Importamos la función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que indica si el año dado es bisiesto o no.*\n";

    //Definimos las variables.
    int year;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos al usuario.
        cout << "\nIntroduzca el año que desee consultar: \n";
        cin >> year;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Comprobramos los datos introducidos.
        if (year < 0)

            cout << "Por favor, introduzca un año positivo mayor que cero."; //Mostramos el error.

        else //Mostramos la respuesta.
        {
            cout << "El año " << year << (bisiesto(year) ? " es" : " NO es") << " bisiesto." <<endl;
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

//Creamos nuestra función.
bool bisiesto (int& year)
{
    return ((year % 4 == 0 and year % 100 != 0) || (year % 400 == 0));
}