//Programa: Actividad1_13.cpp
/*
    Propósito:
    Realice un programa para calcular el volumen del cuerpo geométrico 
    que se obtiene al restar a un cilindro de radio r cm y altura h1, un cono de 
    generatriz g cm, radio r cm y altura h2 menor que la del cilindro.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 10/10/2021


#include <iostream>
#include <cmath>
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n*Programa que calcula el volumen del cuerpo geométrico comprendido entre un cilidro y un cono.*\n";

    //Definimos las variables y las constantes.
    double radio, altura_cilindro, generatriz, altura_cono, volumen_cilindro, volumen_cono, volumen_encerrado;
    const double pi = 3.141592;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a números double.
    {
        //Solicitud de datos.
        cout << "\n¿Cuál es el radio del cilindro/cono?\n";
        cin >> radio;
        
        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Qué altura tiene el cilindro?\n";
        cin >> altura_cilindro;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        cout << "¿Cuál es el valor de la generatriz del cono?\n";
        cin >> generatriz;

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Comprobamos los datos introducidos por el usuario.
        if (radio <= 0 || altura_cilindro <= 0 || generatriz <= 0)
        
            cout << "Error, introduzca valores positivos distintos de cero."; //Mostramos el error.
        
        else //Si los datos son correctos, el programa sigue.
        {
            if (radio > generatriz) //Evitamos que el resultado del radicando sea negativo.

                cout << "Error, el valor del radio no puede ser mayor que el de la generatriz."; //Mostramos el error.

            else //Si los datos son correctos, el programa sigue.
            {
                //Calculamos la altura del cono.
                double altura_cono = sqrt(pow(generatriz,2)-pow(radio,2));
                
                //Comprobamos si la altura del cono es mayor que la del cilindro.
                if (altura_cono > altura_cilindro)
                
                    cout << "\nError, la altura del cono es mayor que la del cilindro.\n"; //Mostramos el error.
                
                else //Si los datos son correctos, el programa sigue.
                {
                    //Realizamos los cálculos.
                    double volumen_cilindro = (altura_cilindro * pi * pow(radio,2));
                    double volumen_cono = ((1 / 3.0) * pi * pow(radio,2) * altura_cono);
                    double volumen_encerrado = (volumen_cilindro - volumen_cono);

                    //Mostramos el resultado.
                    cout << "\nVolumen del cilindro: " << volumen_cilindro;
                    cout << "\nVolumen del cono: " << volumen_cono;
                    cout << "\nEl volumen del cuerpo geométrico encerrado es de: " << volumen_encerrado << " centímetros al cubo.\n";
                }   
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