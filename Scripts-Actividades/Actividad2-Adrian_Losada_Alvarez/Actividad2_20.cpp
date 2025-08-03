//Programa: Actividad2_20.cpp
/*  
Propósito:
Escribir un programa que una vez leída una hora de un reloj digital con calendario, en formato horas, minutos, 
segundos, día, mes y año, indique que fecha y que hora marcará dentro de X segundos.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 20/10/2021


#include <iostream>
#include <limits.h>
using namespace std;
void lectura_fecha (int&, int&, int&, int&, int&, int&, int&); //Importamos nuestra función.
void calcular_fecha (int& h, int& min, int& seg, int& dias, int& mes, int& year, int&); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que una vez introducida una fecha, muestra una nueva tras darle un número de segundos.*\n";

    //Definimos las variables.
    int h, min, seg, dias, mes, year, seg_sumar, seg_total, dias_total;

    //Llamamos a la función.
    lectura_fecha (h, min, seg, dias, mes, year, seg_sumar);

    //Llamamos a la función.
    calcular_fecha (h, min, seg, dias, mes, year, seg_sumar);


    //Fin del programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Creamos nuestra función.
void lectura_fecha (int& h, int& min, int& seg, int& dias, int& mes, int& year, int& seg_sumar)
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

        do
        {     
            cout << "Introduzca el día: ";
            cin >> dias;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        }
        while (dias < 0 or dias > 30);

        do
        {   
            cout << "Introduzca el mes: ";
            cin >> mes;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        }
        while (mes < 0 or mes > 12);

        cout << "Introduzca el año: ";
        cin >> year;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Mostramos los datos introducidos.
        cout << "\nLa fecha introducida es: "<<h<<":"<<min<<":"<<seg<<" "<<dias<<"/"<<mes<<"/"<<year<<endl;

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
        }
        while (seg_sumar < 0 or seg_sumar > INT_MAX);
    }

    //Mostramos los errores de las excepciones.
    catch (...)
    {
        cout << "\nError, introduzca valores válidos." << endl;
    }
}

//Creamos nuestra función.
void calcular_fecha (int& h, int& min, int& seg, int& dias, int& mes, int& year, int& seg_sumar)
{
    //Definimos las variables.
    int seg_total, dias_total;

    //Cálculos.
    seg_total = h * 3600 + min * 60 + seg + seg_sumar;
    dias_total = seg_total / 86400;
    seg_total = seg_total % 86400;

    h = seg_total / 3600;
    min = (seg_total % 3600) / 60;
    seg = (seg_total % 3600) % 60;

    dias = dias + dias_total;

    //Generamos un bucle en el que si los días llegan a 30 se añade 1 mes.
    while (dias > 30)
    {
        dias = dias - 30;
        mes = mes + 1;
    }

    //Generamos un bucle ne el que si los meses llegan a 12 se añade 1 año.
    while (mes > 12)
    {
        mes = mes - 12;
        year = year + 1;
    }
    
    //Mostramos el resultado.
    cout << "\nLa fecha final será: "<<h<<":"<<min<<":"<<seg<<" "<<dias<<"/"<<mes<<"/"<<year<<endl;
}