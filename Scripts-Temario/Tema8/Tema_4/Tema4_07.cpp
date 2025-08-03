#include <iostream>
using namespace std;
double Potencia (int , int );
//Necesita: dos enteros, x e y
//Devuelve: x elevado a y
int main() {
	int a,b;
	cout<<"Dame a y b para hacer a elevado a b";
	cin>>a>>b;
	double pot=Potencia(a,b);
	cout<<a<<" elevado a "<<b<<" = "<<pot<<endl;
	return 0;
}
double Potencia(int x, int y) 
{
	double resultado=1;
	while ( y>=1 ) 
	{
		resultado=resultado*x;
		y--; 
	}
	return resultado;
}

