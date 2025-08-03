//Programa: Actividad2_.cpp
//Propósito: 
//Autor: Adrián Losada Álvarez
//Fecha: 


#include <iostream>
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n**\n";

    //Definimos las variables.

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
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