#include <iostream>
using namespace std;
long int cuadrado (int);
int main()
{
	int numero;
	cout<<"Introducir un numero:";
	cin>>numero;
	cout<<"El cuadrado de:"<<numero<<" es:" <<cuadrado(numero)<<endl;
	system("PAUSE");
	return 0;
}
long int cuadrado (int lado)
{
return (lado*lado);
}

