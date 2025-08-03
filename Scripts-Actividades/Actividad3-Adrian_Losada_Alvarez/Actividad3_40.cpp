//Programa: Actividad3_40.cpp
//Propósito: Escribir un programa que reciba una frase y cuente cuantas de las palabras que contiene la frase tienen 3 o más vocales diferentes
//Autor: Adrián Losada Álvarez
//Fecha: 16/11/2021


#include <iostream>
#include <cstring> //Para poder usar strlen.
using namespace std;
//Importamos las funciones.
#define max_caracteres 255
void convertir_a_minuscula(char frase[max_caracteres]);
void contar_vocales_por_palabra(char frase[max_caracteres]);
int main()
{
    //Enunciado.
    cout << "\n*Programa que recibe una frase y cuenta cuantas palabras tienen 3 o más vocales diferentes.*\n";

    //Definimos las variables.
    char frase[max_caracteres];
    int vocales_diferentes;

    try //Usamos try_throw_catch para evitar que se introduzcan valores distintos a los solicitados.
    {
        //Solicitamos los datos.
        cout << "\nEscriba la frase a estudiar: ";
        fgets(frase, max_caracteres, stdin);

        if (cin.fail())
        {
            cin.clear();
            throw 1;
        }

        convertir_a_minuscula(frase); //Pasamos todas las letras a minúsculas.
        contar_vocales_por_palabra(frase); //Contamos las vocales de cada palabra de la cadena.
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
void convertir_a_minuscula(char frase[max_caracteres])
{
    //Realizamos las operaciones.
    for (int i = 0; i < strlen(frase); i++)
    {
        frase[i] = tolower(frase[i]); //Pasamos a minúscula letra a letra.
    }
}

//Creamos la función.
void contar_vocales_por_palabra(char frase[max_caracteres])
{
    //Definimos las variables.
    int vocal_a = 0;
    int vocal_e = 0;
    int vocal_i = 0;
    int vocal_o = 0;
    int vocal_u = 0;
    int vocales_diferentes;
    int palabras_vocales_dif;
    
    //Realizamos las operaciones.
    //Creamos un bucle que recorra toda la cadena introducida.
    for (int i = 0; i < strlen(frase); i++)
    {
        /*Como no nos interesa cuantas veces se repite una vocal, 
        solamente nos interesa si esa vocal está en la palabra o no, 
        le damos el valor 1 si la palabra la tiene y sino, tendrá el valor 0.*/
        switch (frase[i])
        {
            case 'a':

                vocal_a = 1;
                break;

            case 'e':

                vocal_e = 1;
                break;

            case 'i':

                vocal_i = 1;
                break;

            case 'o':

                vocal_o = 1;
                break;

            case 'u':

                vocal_u = 1;
                break;
            
            case ' ': //Utilizamos este "case" para "separar" las palabras de la cadena (si están todas pegadas se entenderá que es solo 1 palabra).

                vocales_diferentes = vocal_a + vocal_e + vocal_i + vocal_o + vocal_u;

                if (vocales_diferentes >= 3)

                    palabras_vocales_dif = palabras_vocales_dif + 1;

                //Reiniciamos el valor de las variables para la próxima palabra.
                vocal_a = 0;
                vocal_e = 0;
                vocal_i = 0;
                vocal_o = 0;
                vocal_u = 0;
                break;
            
            case '\n': //Utilizamos este "case" para contar también la última palabra.

                vocales_diferentes = vocal_a + vocal_e + vocal_i + vocal_o + vocal_u;

                if (vocales_diferentes >= 3)

                    palabras_vocales_dif = palabras_vocales_dif + 1;

                //En este "case" no es necesario reiniciar el valor de las vocales a 0, debido a que es la última palabra de la cadena.
                break;
            
            default: //Si es una consonante o cualquier otro caracter.
            
                break;
        }
    }

    //Mostramos el resultado.
    cout << "En la cadena introducida hay " << palabras_vocales_dif << " palabras con 3 o más vocales diferentes." << endl;
}