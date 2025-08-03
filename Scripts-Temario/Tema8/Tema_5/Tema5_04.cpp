#include <iostream>
using namespace std;
void leer (int, double V[]);
void escribir(int, double lista[]);
void copiar(int,double A[],double B[]);
int main() 
{ 
	int cuantos; 
	cout<<"Dame cuantos elementos vas a usar:"<<endl;
	cin>>cuantos;
	double V_a[cuantos];
	double V_b[cuantos];
	leer(cuantos,V_a);
	copiar(cuantos,V_a,V_b);
	escribir(cuantos,V_b); 
	system("PAUSE"); 
	return 0;
} 

void leer (int n,double V[]) 
{ 
	int i; 
	cout<<"teclea los elementos del vector:"<<endl; 
	for(i=0;i<n;i++)
	{
		cout<<"Elemento "<<i<< ":";
		cin>>V[i];
	}
}
void escribir(int n,double V[]) 
{ 
	int i; 
	for(i=0;i<n;i++) 
		cout<<V[i]<<endl; 
} 
void copiar(int n,double A[],double B[]) 
{ 
	int j;
	for (j=0;j<n;j++) 
	   B[j]=A[j]; 
} 

