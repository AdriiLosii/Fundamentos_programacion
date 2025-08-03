//Programa: Actividad2_01.cpp
//Propósito: Escribir un programa que una vez leída una hora de un reloj digital en formato horas, minutos, segundos, indique que hora marcará dentro de x segundos.
//Autor: Adrián Losada Álvarez
//Fecha: 20/10/2021


#include <iostream>
#include <limits.h>
using namespace std;
void lectura_fecha (int&, int&, int&, int&); //Importamos nuestra función.
void calcular_fecha (int&, int&, int&, int&); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que una vez leída una hora, indica que hora marcará dentro de los segundos dados.*\n";

    //Definimos las variables.
    int h, min, seg, seg_sumar, seg_total;

    //Llamamos a la función.
    lectura_fecha (h, min, seg, seg_sumar);

    //Llamamos a la función.
    calcular_fecha (h, min, seg, seg_sumar);

    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Creamos nuestra función.
void lectura_fecha (int& h, int& min, int& seg, int& seg_sumar)
{
    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos y verificamos que sean correctos con do_while.
        do
        {
            cout << "\nIntroduzca las horas: ";
            cin >> h;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        } 
        while (h < 0 or h > 23);

        do
        {
            cout << "Introduzca los minutos: ";
            cin >> min;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        }
        while (min < 0 or min > 59);

        do
        {
            cout << "Introduzca los segundos: ";
            cin >> seg;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        }
        while (seg < 0 or seg > 59);

        //Mostramos los datos introducidos.
        cout << "\nLa hora introducida es: "<<h<<":"<<min<<":"<<seg<<endl;

        //Solicitamos los segundos a sumar.
        do
        {
            cout << "\n¿Cuántos segundos quiere que pasen?\n";
            cin >> seg_sumar;
                
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }

        } while (seg_sumar < 0 or seg_sumar > INT_MAX);
    }

    //Mostramos los errores de las excepciones.
    catch (...)
    {
        cout << "\nError, introduzca valores válidos." << endl;
    }
}

//Creamos nuestra función.
void calcular_fecha (int& h, int& min, int& seg, int& seg_sumar)
{
    //Definimos las variables.
    int seg_total;

    //Cálculos.
    seg_total = h * 3600 + min * 60 + seg + seg_sumar;
    h = (seg_total / 3600);
    min = (seg_total % 3600) / 60;
    seg = (seg_total % 60) % 60;

    //Mostramos el resultado.
    cout << "\nLa hora final será: "<<h<<":"<<min<<":"<<seg<<endl;
}