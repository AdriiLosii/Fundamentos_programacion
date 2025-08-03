#include <iostream>
using namespace std;
int cuadrado (int);
int main()
{
	int lado2,lado1;
	cout<<"Dame el lado 1:";
	cin>>lado1;
	cout<<"Dame el lado 2:";
	cin>>lado2;
	cout<<"El resultado de la diferencia de cuadrados es:"<<cuadrado(lado1)-cuadrado(lado2)<<endl;
	system("PAUSE");
	return 0;
}
int cuadrado (int lado)
{
return (lado*lado);
}

