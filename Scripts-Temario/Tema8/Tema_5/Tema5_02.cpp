#include<iostream>
using namespace std;
const int TAM=10;
void leer(int x[],int);
void sumar(int a[],int b[],int c[],int);
void escribir (int x[],int);

int main()
{
    int a[TAM],b[TAM],c[TAM]; 
      int n;
    do{
       cout << "Cuantos elementos vas a usar? ";
       cin >> n;
      }while(n>TAM);
    cout << "Introduce los elementos del vector a\n";
    leer(a,n);
    cout << "Introduce los elementos del vector b\n";
    leer(b,n);
    sumar(a,b,c,n);
    cout << "Los elementos del vector suma son\n";
    escribir(c,n);
    system("pause");
    return 0;
}
void leer(int x[],int n)
{
	for (int i=0;i<n;i++) 
	{
	   cout << "Introduce elemento [" << i<<"] ";
	   cin >> x[i];
    }
}
void sumar(int a[],int b[],int c[],int n)
{ 
	for (int i=0;i<n;i++)
		c[i]=a[i]+b[i];
}
void escribir (int x[], int n)
{
	for (int i=0;i<n;i++) 
		cout << x[i] << " ";
	cout<<endl;
}

