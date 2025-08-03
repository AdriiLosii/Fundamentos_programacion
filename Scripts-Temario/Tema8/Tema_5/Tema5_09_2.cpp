#include<iostream>
#define TAM_Palabra 50
using namespace std;
/*Devuelve la palabra tecleada y su longitud*/
int leepalabra (char pal[TAM_Palabra]);
bool espalindromo (char pal[TAM_Palabra], int );

int main () 
{
    char palabra[TAM_Palabra];
    int long_palabra;
  	long_palabra=leepalabra(palabra);
    if (espalindromo(palabra, long_palabra))
        cout<<"Es un PALINDROMO" << endl;
    else
        cout<<"No es un PALINDROMO" << endl;
    return 0;
} // fin del main
/*Devuelve la palabra tecleada y su longitud*/
int leepalabra (char pal[TAM_Palabra])
{
    char letra;
    int L=0;
    cout<<"Introduzca la palabra (finalizar con '*')" << endl;
    do {
		cin>>letra;
        if (letra!='*') 
		{
            pal[L]=letra;
            L++;
		}
    	}while (letra!='*');
    return L;
} // fin de leepalabra
bool espalindromo (char pal[TAM_Palabra], int l)
{

	for (int i=0; i<l/2; i++) 
        if (pal[i]!=pal[l-1-i])
            return false;
    return true;
} // fin de espalindromo

