#include<iostream>
#include<cstdio>  // Para getchar()
#include<cctype>  // Para tolower()
#define TAM_Palabra 50
using namespace std;
int leepalabra (char pal[]);
bool espalindromo (char pal[],int);
int main () 
{
    char palabra[TAM_Palabra];
    int long_palabra;
    long_palabra=leepalabra(palabra);
    cout<<palabra<<"\t";
    if(espalindromo (palabra,long_palabra))
      cout<<"Es un PALINDROMO"<<endl;
    else
      cout<<"No es un PALINDROMO"<<endl;
    system("PAUSE");
    return 0;
} // fin del main
/*Devuelve la palabra tecleada y su longitud*/
int leepalabra (char pal[TAM_Palabra])
{
    char letra;
    int l=0;
    cout<<"Introduzca la palabra (finalizar con '*')" << endl;
   do {
      letra=getchar();
      if ((letra!='*') && (letra!=' ')) // No escribe los caract. “*” ni “ “       	
		{
			pal[l]=tolower(letra);  
			l++;
		}
    }while (letra!='*');
    return l;
}  // fin de leepalabra

bool espalindromo (char pal[TAM_Palabra],int l)
{
    for (int i=0; i<l/2; i++) 
        if (pal[i]!=pal[l-i-1])
            return false;
    return true;
} // fin de espalindromo
