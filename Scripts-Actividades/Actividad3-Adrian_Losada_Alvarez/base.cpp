//Programa: Actividad3_.cpp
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
        printf("\033c"); //Borramos la pantalla
        cout << "\nError, ha ocurrido algo inesperado.\n" << endl;
        exit (-1); //Finalizamos el programa.
    }

    //Finalizamos el programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore();
    return 0;
}