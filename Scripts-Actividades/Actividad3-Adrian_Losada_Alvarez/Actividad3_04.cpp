//Programa: Actividad3_04.cpp
/*
Propósito: 
    Implementar un programa en el que dados dos vectores de enteros ordenados incrementalmente de N y M elementos
    respectivamente, devuelve un vector ordenado de elementos N + M como resultado de la mezcla de los dos primeros.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 07/11/2021


#include <iostream>
#include <vector> //Importamos vectores.
#include <algorithm>
using namespace std;
//Importamos las funciones.
int solicitud_longitud_N();
int solicitud_longitud_M();
int solicitud_vector_N();
int solicitud_vector_M();
void calcular_vector_NM(vector<int> vector_N, vector<int> vector_M);
int main()
{
    //Enunciado.
    cout << "\n*Programa que dados dos vectores de enteros ordenados incrementalmente de N y M elementos respectivamente., devuelve un vector ordenado de elementos N + M.*\n";

    //Definimos las variables.
    int j, longitud_N, longitud_M;

    //Definimos los vectores, los vectores funcionan de manera similar a las listas de python y se definen de la siguiente manera:
    vector<int> vector_N;
    vector<int> vector_M;

    //Llamamos a la función.
    longitud_N = solicitud_longitud_N();

    //Definimos el valor inicial del contador.
    j = 0;

    while (j < longitud_N)
    {
        //Agregamos los datos introducidos al vector.
        vector_N.push_back(solicitud_vector_N());

        //Añadimos un contador.
        j = j + 1;
    }

    //Llamamos a la función.
    longitud_M = solicitud_longitud_M();

    //Restablecemos el valor del contador.
    j = 0;

    while (j < longitud_M)
    {
        //Agregamos los datos introducidos al vector.
        vector_M.push_back(solicitud_vector_M());

        //Añadimos un contador.
        j = j + 1;
    }

    //Llamamos a la función.
    calcular_vector_NM(vector_N, vector_M);

    //Finalizamos el programa.
    cout << "\nPulsa ENTER para finalizar." << endl;
    cin.ignore().get();
    return 0;
}

//Creamos la función.
int solicitud_longitud_N()
{
    //Definimos las variables de la función.
    int longitud_N;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Preguntamos que longitud tendrá el primer vector, a su vez evitamos que introduzcan un valor menor o igual que 0 con do_while.
        do
        {
            cout << "¿Cuántos elementos tendrá el vector N?" << endl;
            cin >> longitud_N;
        
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }

        } while (longitud_N <= 0); //Evitamos que se introduzca un valor negativo o igual a 0.
    }
    
    //Mostramos los errores de las excepciones.
    catch (...)
    {
        printf("\033c"); //Borramos la pantalla
        cout << "\nError, ha ocurrido algo inesperado.\n" << endl;
        exit (-1); //Finalizamos el programa.
    }

    //Devolvemos el valor de la variable al programa principal.
    return longitud_N;
}

//Creamos la función.
int solicitud_longitud_M()
{
    //Definimos las variables de la función.
    int longitud_M;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Preguntamos que longitud tendrá el segundo vector, a su vez evitamos que introduzcan un valor menor o igual que 0 con do_while.
        do
        {
            cout << "¿Cuántos elementos tendrá el vector M?" << endl;
            cin >> longitud_M;
        
            if (cin.fail())
            {
                cin.clear();
                throw 1;
            }
        
        } while (longitud_M <= 0); //Evitamos que se introduzca un valor negativo o igual a 0.
    }
    
    //Mostramos los errores de las excepciones.
    catch (...)
    {
        printf("\033c"); //Borramos la pantalla
        cout << "\nError, ha ocurrido algo inesperado.\n" << endl;
        exit (-1); //Finalizamos el programa.
    }

    //Devolvemos el valor de la variable al programa principal.
    return longitud_M;
}

//Creamos la función.
int solicitud_vector_N()
{
    //Definimos las variables de la función.
    int N;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        cout << "Introduzca los enteros del vector N: ";
        cin >> N;
                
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

    //Devolvemos el valor de la variable al programa principal.
    return N;
}

//Creamos la función.
int solicitud_vector_M()
{
    //Definimos las variables de la función.
    int M;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        cout << "Introduzca los enteros del vector M: ";
        cin >> M;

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

    //Devolvemos el valor de la variable al programa principal.
    return M;
}

//Creamos la función.
void calcular_vector_NM(vector<int> vector_N, vector<int> vector_M)
{
    //Definimos los vectores.
    vector<int> vector_NM;

    //Juntamos las listas en una nueva.
    vector_NM.insert(vector_NM.begin(), begin(vector_N), end(vector_N));
    vector_NM.insert(vector_NM.end(), begin(vector_M), end(vector_M));

    //Ordenamos la lista nueva en orden ascendente.
    sort(vector_NM.begin(), vector_NM.end());

    //Mostramos el resultado.
    cout << "La lista N + M ordenada incrementalmente quedaría: " << endl;
    for (int i = 0; i < vector_NM.size(); i++)
    {
        cout << vector_NM[i] << " ";
    }
}