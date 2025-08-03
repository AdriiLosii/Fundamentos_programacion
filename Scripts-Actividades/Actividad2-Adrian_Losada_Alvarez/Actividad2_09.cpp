//Programa: Actividad2_09.cpp
/*
Propósito:
Hacer un programa que lea la longitud de tres segmentos y diga si pueden formar un triángulo y, en el caso de que lo 
formen, de que tipo es: Equilátero, Isósceles o Escaleno.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 17/10/2021


#include <iostream>
using namespace std;
bool puede_formar_triangulo (double lado1, double lado2, double lado3); //Importamos la función.
void tipo_triangulo (double lado1, double lado2, double lado3); //Importamos la función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que lee la longitud de tres segmentos e indica si pueden formar un triángulo, y si puede, del tipo que es.\n";

    //Definimos las variables.
    double lado1, lado2, lado3;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿Qué longitud tiene el primer lado?\n";
        cin >> lado1;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Qué longitud tiene el segundo lado?\n";
        cin >> lado2;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Qué longitud tiene el tercer lado?\n";
        cin >> lado3;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Comprobamos que los datos introducidos por el usuario sean correctos.
        if (lado1 <= 0 or lado2 <= 0 or lado3 <= 0)

            cout << "Error, introduce valores mayores que 0."; //Mostramos el error.

        else //Si son correctos.
        {
            if (puede_formar_triangulo(lado1, lado2, lado3)) //Miramos si pueden formar un triángulo (Llamamos a la función).
            {
                tipo_triangulo (lado1, lado2, lado3);
            }

            else //Si no pueden formar un triángulo.
            
                cout << "Error, los lados introducidos no pueden formar un triángulo."; //Mostramos el error.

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
bool puede_formar_triangulo (double lado1, double lado2, double lado3)
{
    return ((lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1));
}

//Creamos nuestra función.
void tipo_triangulo (double lado1, double lado2, double lado3)
{
    if ((lado1 == lado2) and (lado2 == lado3)) //Equilátero (3 lados iguales).

        cout << "\nSi se podría formar un triángulo y sería equilátero.\n";
                
    else if ((lado1 == lado2) or (lado1 == lado3) or (lado2 == lado3)) //Isósceles (2 lados iguales).

        cout << "\nSi se podría formar un triángulo y sería isósceles.\n";
                
    else if (lado1 != lado2 != lado3) //Escaleno (0 lados iguales).

        cout << "\nSi se podría formar un triángulo y sería escaleno.\n";
}