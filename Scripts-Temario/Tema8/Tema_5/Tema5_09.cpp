#include<iostream>
#define TAM_Palabra 50
using namespace std;
bool espalindromo (char pal[TAM_Palabra]);
int main () 
{
    char palabra[TAM_Palabra];
    // Lee la palabra
    cout<<"Introduzca la palabra o frase (finalizar con '*')" << endl;
    cin>>palabra;
    /*Llama a la función y muestra el resultado*/
    cout<<palabra<<endl<<endl;
    system("pause");
    if (espalindromo(palabra))
 		cout<<"Es un PALINDROMO"<<endl;
    else
		cout<<"No es un PALINDROMO"<<endl;
	system("pause");    
	return 0;
} // fin de main


// Devuelve “true” si pal es palindromo
bool espalindromo (char pal[TAM_Palabra])
{   
int i, n=0;
// Calcula la longitud de la palabra
    while ((pal[n]!='*')&& (n<TAM_Palabra)) 
	    n++;
   /*Va comparando letra del principio con  letra del final, excluido “*” */
    for (i=0; i<(n-1)/2; i++) 
	    if (pal[i]!=pal[n-i-1])
            return false;
    return true;
} // fin de espalindromo

