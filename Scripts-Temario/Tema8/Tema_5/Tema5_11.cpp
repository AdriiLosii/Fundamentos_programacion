#include <iostream>
#include <cstring>
using namespace std;
#define MAXLETRAS 20
void leer(char palabra[]);
void escribir(char palabra[]);
int main (void)
{
	char palabra[MAXLETRAS];
    leer(palabra);
    escribir(palabra);
	system("PAUSE"); 
	return 0;
}
void leer (char palabra[]) 
{
   	cout<<"Teclee una cadena de caracteres:"<<endl;
   	gets(palabra);
}
void escribir (char palabra[])
{
	int primera=0,ultima; 
	ultima=strlen(palabra)-1;
	for(int i=ultima;i>=primera;i--)
	    cout<<palabra[i];
	cout<<endl;
}

