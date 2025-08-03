//Programa: Actividad3_24.cpp
/*
Propósito:
    Escriba un programa en el que en base en la declaración del siguiente vector.
    L = ['B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z']
    Imprima todas las matrículas españolas en pantalla.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 15/11/2021


#include <iostream>
using namespace std;
void matriculas(); //Importamos la función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que muestra todas las matriculas españolas.*\n";

    //Definimos las variables.
    int a;

    //Creamos un inicio del programa.
    cout << "\nPulse ENTER para iniciar el programa.";
    cin.ignore();

    //Llamamos a la función.
    matriculas();

    //Finalizamos el programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore();
    return 0;
}

//Creamos la función.
void matriculas()
{
    //Definimos las listas y escribimos los valores.
    char letras[21] = {'B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z'};
    char numeros[10] = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'};

    //Creamos el bucle.
    for (char l1 : letras)
    {
        for (char l2 : letras)
        {
            for (char l3 : letras)
            {
                for (char n1 : numeros)
                {
                    for (char n2 : numeros)
                    {
                        for (char n3 : numeros)
                        {
                            for (char n4 : numeros)
                            {
                                cout << n1 << n2 << n3 << n4 << " " <<l1 << l2 << l3 << endl; //Mostramos la matrícula.
                            }
                        }
                    }
                }
            }
        }
    }
}