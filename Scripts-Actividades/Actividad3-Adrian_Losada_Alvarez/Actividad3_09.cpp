//Programa: Actividad3_09.cpp
/*
Propósito:
    Implementa un programa con matrices cuadradas, asumiendo que siempre son de un tamaño determinado N × N.
    Los procedimientos deben incluirse para la inicialización de la matriz según lo solicite el usuario: todo ceros, todo unos, unos
    en la diagonal principal y en la secundaria y ceros en el resto. Dependiendo de la elección del usuario, la matriz se recorrerá
    una sola vez con la inicialización correspondiente.
*/ 
//Autor: Adrián Losada Álvarez
//Fecha: 15/11/2021


#include <iostream>
#include <cstring>
using namespace std;
//Importamos las funciones y definimos los valores máximos.
#define max_columnas 99
#define max_filas 99
void todo_ceros(int M[][max_columnas], int);
void todo_unos(int M[][max_columnas], int);
void unos_diagonales(int M[][max_columnas], int);
void mostrar_matriz(int M[][max_columnas], int);
int main()
{
    //Enunciado.
    cout << "\n*Programa que muestra la matriz solicitada.*\n";

    //Definimos las variables.
    int matriz[max_filas][max_columnas];
    int rango;
    char opcion;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        do{
            cout << "\nIntroduzca el rango de la matriz N * N (Máximo 99): ";
            cin >> rango;
            
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        } while (rango <= 0 or rango > 99);
    }

    //Mostramos los errores de las excepciones.
    catch (...)
    {
        printf("\033c"); //Borramos la pantalla
        cout << "\nError, ha ocurrido algo inesperado.\n" << endl;
        exit (-1); //Finalizamos el programa.
    }

    //Creamos el menú.
    cout << "\n¿Qué matriz quiere? (Introduzca: a, b, c)\n";
    cout << "a) Todo ceros.\n";
    cout << "b) Todo unos.\n";
    cout << "c) Unos en la diagonal principal y en la secundaria y ceros en el resto\n";
    cin >> opcion;

    switch (opcion)
    {
        case 'a' : case 'A':
            
            todo_ceros(matriz, rango); //Llamamos a la función para crear la matriz.
            mostrar_matriz(matriz, rango); //Llamamos a la función para mostrar la matriz.
            cin.ignore();
            break;
        
        case 'b' : case 'B':
            
            todo_unos(matriz, rango); //Llamamos a la función para crear la matriz.
            mostrar_matriz(matriz, rango); //Llamamos a la función para mostrar la matriz.
            cin.ignore();
            break;

        case 'c' : case 'C':
            
            unos_diagonales(matriz, rango); //Llamamos a la función para crear la matriz.
            mostrar_matriz(matriz, rango); //Llamamos a la función para mostrar la matriz.
            cin.ignore();
            break;
        
        default:

            cout << "\nError, introduzca una opción válida.\n"; //Mostramos el error si introducen una letra distinta a las indicadas.
            cin.ignore();
            break;
    }

    //Finalizamos el programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore();
    return 0;
}

//Creamos la función.
void todo_ceros(int M[][max_columnas], int rango)
{
    //Realizamos las operaciones.
    for (int i = 0; i < rango; i++)
    {
        for (int j = 0; j < rango; j++)
        
            M[i][j] = 0;
    }
}

//Creamos la función.
void todo_unos(int M[][max_columnas], int rango)
{
    //Realizamos las operaciones.
    for (int i = 0; i < rango; i++)
    {
        for (int j = 0; j < rango; j++)
        
            M[i][j] = 1;
    }
}

//Creamos la función.
void unos_diagonales(int M[][max_columnas], int rango)
{
    //Realizamos las operaciones.
    for (int i = 0; i < rango; i++)
    {
        for (int j = 0; j < rango; j++)
        {
            if ((i == j) or ((i + j) == (rango - 1)))
            
                M[i][j] = 1;

            else
            
                M[i][j] = 0;
        }
    }
}

//Creamos la función.
void mostrar_matriz(int M[][max_columnas], int rango)
{
    //Realizamos las operaciones.
    for (int i = 0; i < rango; i++)
    {
        for (int j = 0; j < rango; j++)
        {
            cout<<M[i][j] << " "; //Escribimos número a número los elementos de la fila.
        }

        cout<<endl; //Una vez terminada la fila, saltamos de línea para escribir la siguiente.
    } 
}