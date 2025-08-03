//Programa: Xullo_02.cpp
/*
Propósito:
    Hacer un programa en C++ que solicite la dimensión de la matriz al usuario (entre 3 y 5 
    inclusive), solicite los elementos de la matriz y compruebe si la matriz dada es un 
    cuadrado mágico
*/
//Autor: Adrián Losada Álvarez
//Fecha: 06/01/2022


#include <iostream>
using namespace std;
//Importamos las funciones:
#define max_columnas 5
#define max_filas 5
void solicitar_matriz(int matriz[max_filas][max_columnas], int n);
void mostrar_cuadrado_magico(int matriz[max_filas][max_columnas], int n);
void comprobar_cuadrado_magico(int matriz[max_filas][max_columnas], int n);
int main()
{
    //Enunciado.
    cout << "\n*Programa que verifica si el cuadrado mágico introducido es correcto o no.\n";

    //Definimos las variables.
    int matriz[max_filas][max_columnas];
    int n;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        do{

            //Solicitamos la dimensión del cuadrado mágico.
            cout << "\nIntroduzca la dimensión del cuadrado mágico (entre 3 y 5 inclusive): ";
            cin >> n;

            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }

        } while (n < 3 or n > 5);
        
        solicitar_matriz(matriz, n); //Llamamos a la función para solicitar los números del cuadrado mágico.

        mostrar_cuadrado_magico(matriz, n); //Llamamos a la función para mostrar la matriz introducida.

        comprobar_cuadrado_magico(matriz, n); //Llamamos a la función para comprobar si es un cuadrado mágico o no.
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
    cin.ignore().get();
    return 0;
}

//Creamos la función.
void solicitar_matriz(int matriz[max_filas][max_columnas], int n)
{
    //Solicitamos los números de la matriz.
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            do{

                cout << "\nIntroduzca el número de la posición "<<i<<" "<<j<<": ";
                cin >> matriz[i][j];

            } while (matriz[i][j] > n*n);
        }
    }
}

//Creamos la función.
void mostrar_cuadrado_magico(int matriz[max_filas][max_columnas], int n)
{
    //Mostramos la matriz introducida.
    cout << "\nHas introducido el cuadrado mágico:\n";
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            cout << matriz[i][j] << " "; //Mostramos la fila.
        }

        cout << endl; //Salto de línea para separar la siguiente fila de la anterior.
    }
}

//Creamos la función.
void comprobar_cuadrado_magico(int matriz[max_filas][max_columnas], int n)
{
    //Definimos las variables.
    int numero_magico = 0;
    int numero = 0;

    //Obtenemos el posible número mágico, para ello sumamos la primera fila (por ejemplo).
    for (int i = 0; i < n; i++)
    {
        numero_magico = numero_magico + matriz[0][i];
    }
    

    //Comprobamos las filas.
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            numero = numero + matriz[i][j];
        }
        
        if (numero != numero_magico)
        {
            cout << "\nLa matriz introducida no es un cuadrado mágico.\n";

            //Finalizamos el programa.
            cout << "\nPulsa ENTER para finalizar." << endl;
            cin.ignore().get();
            exit (-1);
        }
        

        numero = 0;
    }
    
    //Comprobamos las columnas.
    for (int j = 0; j < n; j++)
    {
        for (int i = 0; i < n; i++)
        {
            numero = numero + matriz[i][j];
        }

        if (numero != numero_magico)
        {
            cout << "\nLa matriz introducida no es un cuadrado mágico.\n";

            //Finalizamos el programa.
            cout << "\nPulsa ENTER para finalizar." << endl;
            cin.ignore().get();
            exit (-1);
        }

        numero = 0;
    }
    
    //Comprobamos la primera diagonal.
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            if (j == i)
            {
                numero = numero + matriz[i][j];
            }  
        }
    }

    if (numero != numero_magico)
    {
        cout << "\nLa matriz introducida no es un cuadrado mágico.\n";

        //Finalizamos el programa.
        cout << "\nPulsa ENTER para finalizar." << endl;
        cin.ignore().get();
        exit (-1);
    }

    numero = 0;

    //Comprobamos la segunda diagonal.
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            if (i + j == n - 1)
            {
                numero = numero + matriz[i][j];
            }  
        }
    }

    if (numero != numero_magico)
    {
        cout << "\nLa matriz introducida no es un cuadrado mágico.\n";

        //Finalizamos el programa.
        cout << "\nPulsa ENTER para finalizar." << endl;
        cin.ignore().get();
        exit (-1);
    }

    //Si ninguno de los if() se activó.
    cout << "\nLa matriz introducida es un cuadrado mágico.\n";
}