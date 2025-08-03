//Programa: Actividad3_20.cpp
/*
Propósito:
    Realice una función que recibe un número entero largo sin signo y devuelve una cadena de caracteres con el entero
    convertido a hexadecimal, y otra función que recibe una cadena de caracteres que contiene un número hexadecimal y devuelve
    el número entero correspondiente.
*/
//Autor: Adrián Losada Álvarez
//Fecha: 16/11/2021


#include <iostream>
#include <cstring> //Para poder usar strlen y strcspn.
#include <cmath> //Para poder usar pow.
using namespace std;
//Importamos las funciones.
#define max_caracteres 255
void entero_a_hexadecimal(long long entero);
long long valor_decimal_de_hexadecimal(char elemento, int longitud);
long long hexadecimal_a_entero(char *hexadecimal, int longitud);
int main()
{
    //Enunciado.
    cout << "\n*Programa que convierte un número decimal a hexadecimal y viceversa.*\n";

    //Definimos las variables.
    long long entero;
    long long entero_convertido;
    char hexadecimal[max_caracteres];
    char opcion;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos (Creamos un menú).
        cout << "\n¿Qué tipo de número quiere introducir? (Escriba: a, b)";
        cout << "\na) Número entero.";
        cout << "\nb) Número hexadecimal.\n";
        cin >> opcion;
        
        switch (opcion)
        {
            case 'a' : case 'A':

                do {
                    cout << "\nIntroduzca el número entero: ";
                    cin >> entero;

                    if (cin.fail())
                    {
                        cin.clear();
                        throw 1;
                    }
                } while (entero <= 0);

                cout << "El número " << entero << " convertido a hexadecimal es: 0x", entero_a_hexadecimal(entero), "\n";
                cin.ignore();
                break;

            case 'b' : case 'B':

                cout << "\nIntroduzca el número hexadecimal: ";
                cin >> hexadecimal;

                if (cin.fail())
                {
                    cin.clear();
                    throw 1;
                }

                //Utilizamos strcspn para obtener la longitud de la cadena introducida (Devuelve el número de elementos de la cadena hasta el salto de línea).
                hexadecimal[strcspn(hexadecimal, "\r\n")] = 0;

                //Llamamos a la función para obtener el verdadero valor en hexadecimal.
                entero_convertido = hexadecimal_a_entero(hexadecimal, strlen(hexadecimal));

                //Mostramos el resultado.
                cout << "El número hexadecimal introducido convertido a entero es: " << entero_convertido << endl;
                cin.ignore();
                break;
            
            default:

                cout << "\nPor favor, introduzca una opción válida.\n";
                cin.ignore();
                break;
        }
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
void entero_a_hexadecimal(long long entero)
{
    //Definimos las variables.
    int hexadecimal[max_caracteres];
    int i = 0;

    //Realizamos las operaciones.
    while (entero > 0)
    {
        hexadecimal[i] = entero % 16;
        entero = entero / 16;
        i = i + 1;
    }

    i = i - 1; //Le restamos 1 para obtener el número de conversiones que se hicieron en el bucle anterior.

    //Utilizamos el contador anterior para recorrer la cadena "i" veces.
    while (i >= 0)
    {
        //Dependiendo del valor de la cadena en la posición "i" se le asignará un valor.
        switch (hexadecimal[i])
        {
            case 10:

                cout << "A";
                break;
            
            case 11:

                cout << "B";
                break;
            
            case 12:

                cout << "C";
                break;

            case 13:

                cout << "D";
                break;

            case 14:

                cout << "E";
                break;

            case 15:

                cout << "F";
                break;
            
            default:

                cout << hexadecimal[i]; //Si es menor que 10 el valor no se modifica.
                break;
        }

        i = i - 1; //Restamos 1 al contador.
    }
}

//Creamos la función.
long long hexadecimal_a_entero(char *hexadecimal, int longitud)
{
    //Definimos las variables.
    long long valor_decimal;
    long long entero = 0;
    int exponente = 0;

    //Realizamos las operaciones.
    for (int i = (longitud - 1); i >= 0; i--)
    {
        //Llamamos a la función para calcular el entero y se lo asignamos a la variable.
        valor_decimal = valor_decimal_de_hexadecimal(hexadecimal[i], longitud);

        entero = entero + valor_decimal * pow(16, exponente); //Multiplicamos el valor decimal obtenido de la función por la base hexadecimal elevada al exponente correspondiente.

        exponente = exponente + 1; //Incrementamos el valor del exponente.
    }

    //Devolvemos el valor al programa principal.
    return entero;
}

//Creamos la función.
long long valor_decimal_de_hexadecimal(char elemento, int longitud)
{
    //Definimos las variables.
    long long valor_decimal = 0;

    //Dependiendo del carácter leído se le asigna un valor.
    switch (elemento)
    {
        case '0':
                
            valor_decimal = 0;
            break;

        case '1':
                
            valor_decimal = 1;
            break;

        case '2':
                
            valor_decimal = 2;
            break;

        case '3':
                
            valor_decimal = 3;
            break;

        case '4':
                
            valor_decimal = 4;
            break;

        case '5':
                
            valor_decimal = 5;
            break;

        case '6':
                
            valor_decimal = 6;
            break;

        case '7':
                
            valor_decimal = 7;
            break;

        case '8':
                
            valor_decimal = 8;
            break;

        case '9':
                
            valor_decimal = 9;
            break;

        case 'a' : case 'A':
                
            valor_decimal = 10;
            break;

        case 'b' : case 'B':
                
            valor_decimal = 11;
            break;

        case 'c' : case 'C':
                
            valor_decimal = 12;
            break;

        case 'd' : case 'D':
                
            valor_decimal = 13;
            break;

        case 'e' : case 'E':
                
            valor_decimal = 14;
            break;

        case 'f' : case 'F':
                
            valor_decimal = 15;
            break;
            
        default: //Si se introduce un número hexadecimal no válido.

            cout << "Error, introduzca un número hexadecimal válido.";
            cout << endl;
            exit (-1); //Finalizamos el programa.
    }

    //Devolvemos el valor a la función.
    return valor_decimal;
}