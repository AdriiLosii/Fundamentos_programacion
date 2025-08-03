#include <iostream>
#include <cstring>
using namespace std;
#define MAXLETRAS 100
void leer(char cadena[]);
void escribir(char cadena[]);
int main(void)
{
	char frase[MAXLETRAS]; 
	leer(frase); 
	escribir(frase);
	system("PAUSE"); 
	return 0;
}

void leer(char cadena[]) 
{
   cout<<"Teclee una cadena de caracteres:"<<endl;
   gets(cadena);
}
void escribir (char cadena[MAXLETRAS]) 
{ 
	int contador=0; 
	for(int i=0;i<=strlen(cadena);i++) 
		if(isupper(cadena[i]))
		     cadena[i]=tolower(cadena[i]); 
		else
		if(islower(cadena[i])) 
		     cadena[i]=toupper(cadena[i]); 
		else 
		if(isdigit(cadena[i]))
			contador++; 
	cout<<"\nLa cadena tiene "<<contador<<" dígitos numéricos "<<endl; 
	puts(cadena); 
}

