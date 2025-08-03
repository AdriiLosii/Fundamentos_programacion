//Programa: Actividad2_24.cpp
//Propósito: Hacer una función que lea un número entero largo positivo y que construya un triángulo rectángulo con los dígitos del mismo.
//Autor: Adrián Losada Álvarez
//Fecha: 19/10/2021


#include <iostream>
#include <cmath>
using namespace std;
void triangulo_rectangulo (long&); //Importamos nuestra función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que construye un triángulo rectángulo con los dígitos del número dado.*\n";

    //Definimos las variables.
    long numero_inicial;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\n¿Cuál es el número (positivo) que quieres usar?\n";
        cin >> numero_inicial;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Comprobamos que los datos introducidos sean válidos.
        if (numero_inicial < 0)

            cout << "Error, introduce un número positivo.\n"; //Mostramos el error.

        else
        {
            if (numero_inicial < 10)

                cout << "Por favor, introduzca números de 2 cifras o más.\n"; //Mostramos el mensaje.
            
            else //Si son correctos, el código sigue.
            {
                triangulo_rectangulo (numero_inicial);
            }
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

//Definimos las variables de la función.
long numero_inicial, num, digitos, inicio, triangulo;

//Creamos nuestra función.
void triangulo_rectangulo (long& numero_inicial)
{
    //Utilizamos este bucle para contar el número de dígitos que tiene el número introducido.
    num = numero_inicial;

    while (num != 0)
    {
        num = num / 10;
        digitos = digitos + 1;
    }
    cout << "Has introducido un número de " << digitos << " dígitos.\n";

    if (digitos > 10) //Los números de tipo large tienen un rango de 10 dígitos, por lo tanto si introducen uno con más daría problemas.

        cout << "Por favor, introduce un número de 10 dígitos o menos."; //Mostramos el mensaje.

    else
    {
        //Generamos el bucle que crea el triángulo.
        cout << "El triángulo quedaría: \n";

        while (digitos != 0)
        {
            triangulo = numero_inicial * pow(10, (-(digitos - 1)));
            digitos = digitos - 1;
            cout << triangulo << "\n";
        }
    }
}