#include <iostream>
#define TAM 10
using namespace std;
void leer (int V[]);
void copiar (int A[],int B[]);
void escribir (int V[]);
int main() 
{   
	int V_a[TAM]; 
	int V_b[TAM]; 
	leer (V_a); 
	copiar (V_a,V_b); 
	escribir (V_b);
	system("pause");
	return 0;
} 
void leer(int V[]) 
{
	int j; // variable índice 
	for (j=0;j<TAM;j++) 
	{  
		cout<<"Elemento "<<j<< ":";
		cin>>V[j];
	} 
} 
void copiar(int A[],int B[]) 
{   
	int j;
	for (j=0;j<TAM;j++) 
	   B[j]=A[j]; 
} 
void escribir(int V[TAM]) 
{   
	int j; 
    for (j=0;j<TAM;j++) 
        cout<<"El elemento "<<j<<" es "<<V[j]<<endl;
} 

