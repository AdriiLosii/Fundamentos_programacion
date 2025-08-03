//Programa: Actividad3_30.cpp
//Propósito: Cree un programa que le permita hacer más seguras las contraseñas proporcionadas por el usuario.
//Autor: Adrián Losada Álvarez
//Fecha: 17/11/2021


#include <iostream>
#include <cstring>
//Importamos las funciones.
#define max_caracteres 100
void pasar_a_minuscula(char password[max_caracteres], int longitud);
void cambiar_caracter(char password[max_caracteres], int longitud);
using namespace std;
int main()
{
    //Enunciado.
    cout << "\n*Programa que modifica la contraseña introducida por una más segura.*\n";

    //Definimos las variables.
    char password[max_caracteres];
    int aleatorio;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "Introduzca su contraseña.\n";
        fgets(password, max_caracteres, stdin);

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        //Utilizamos strcspn para obtener la longitud de la cadena introducida (Devuelve el número de elementos de la cadena hasta el salto de línea).
        password[strcspn(password, "\r\n")] = 0;

        //Pasamos la contraseña introducida a minúscula.
        pasar_a_minuscula(password, strlen(password));

        //Llamamos a la función para cambiar las vocales.
        cambiar_caracter(password, strlen(password));

        //Mostramos los resultados.
        cout << "La nueva contraseña es: " << password;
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
    cin.ignore();
    return 0;
}

//Creamos la función.
void pasar_a_minuscula(char password[max_caracteres], int longitud)
{
    //Definimos las variables.
    for (int i = 0; i < longitud; i++)
    {
        password[i] = tolower(password[i]);
    }
    
}

//Creamos la función.
void cambiar_caracter(char password[max_caracteres], int longitud)
{
    //Definimos las variables.
    int numero_aleatorio;
    char abecedario[26] = {'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'};

    //Realizamos las operaciones.
    for (int i = 0; i < longitud; i++)
    {
        //Creamos un nuevo número aleatorio cada vez que se recorre 1 carácter.
        numero_aleatorio = rand() % 4;

        //Dependiendo del caracter que haya en la posición "i" se le asigna un valor.
        switch (password[i])
        {
            case 'a' :

                password[i] = '<';
                break;

            case 'e' :

                password[i] = '3';
                break;

            case 'i' :

                password[i] = '1';
                break;

            case 'o' :

                password[i] = '0';
                break;

            case 'u' :

                password[i] = '8';
                break;
            
            case ' ' : case ',' : case '.' :

                password[i] = password[i];
                break;

            default:

                int j = 0;

                //Realizamos un bucle para averiguar la posición de la letra de la contraseña en abecedario[] (Equivalente a index() en python).
                while (j != 26)
                {
                    if (password[i] == abecedario[j])
                    {
                        break;
                    }

                    j = j + 1;
                }

                //Cambiamos la posición del caracter por uno n veces más adelante.
                password[i] = abecedario[(j + numero_aleatorio) % 26]; //Ponemos % 26 por si se llega al final de abecedario[], que vuelva a empezar la lista.
                break;
        }
    }
}