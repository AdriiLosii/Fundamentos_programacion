#include <iostream>
using namespace std;
double cuadrado (double);
int main()
{
	double radio,area;
	const double PI= 3.141593;
	cout<<"Introducir el radio:";
	cin>>radio;
	area=PI*cuadrado(radio);
	cout<<"El area de la circulo es: "<<area<<endl;
	system("PAUSE");
	return 0;
}
double cuadrado (double lado)
{
return (lado*lado);
}

