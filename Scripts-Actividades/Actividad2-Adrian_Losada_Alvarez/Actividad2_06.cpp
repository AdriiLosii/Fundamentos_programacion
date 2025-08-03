//Programa: Actividad2_06.cpp
//Propósito: Escribe una función que reciba un número entero y nos diga si el número es capicúa.
//Autor: Adrián Losada Álvarez
//Fecha: 16/10/2021


#include <iostream>
using namespace std;
int invertido (int numero_inicial, int resto, int numero_invertido); //Importamos la función.
int main()
{
    //Enunciado.
    cout << "\n*Programa que indica si el número escrito es capicúa o no.*\n";

    //Definimos las variables.
    int numero_inicial, resto, numero_invertido;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos al usuario.
        cout << "\nIntroduzca el número que desee consultar: \n";
        cin >> numero_inicial;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }
        
        //Mostramos el resultado seguiendo el criterio.
        if (invertido(numero_inicial, resto, numero_invertido) == numero_inicial)

            cout << "El número " << numero_inicial << " es capicúa.";

        else

            cout << "El número " << numero_inicial << " NO es capicúa.";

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
int invertido (int numero_inicial, int resto, int numero_invertido)
{
    while (numero_inicial != 0)
    {
        resto = numero_inicial % 10;
        numero_inicial = numero_inicial / 10;
        numero_invertido = numero_invertido * 10 + resto;
    }

    return (numero_invertido);
}