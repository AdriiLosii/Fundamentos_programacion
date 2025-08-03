#include <iostream>
using namespace std;
long Potencia (int , int );
//Necesita: dos enteros, x e y
//Devuelve: x elevado a y
int main() 
{
	int a,b;
	cout<<"Introduce dos valores x e y para hacer x elevado a y: ";
	cin >> a >> b;
	long pot=Potencia(a,b);
	cout << a << " elevado a " << b << " = " << pot << endl;
	return 0;
}
long Potencia(int x, int y) 
{
	long resultado=1;
	while ( y>=1 ) 
	{
		resultado=resultado*x;
		y--; 
	}
	return resultado;
}

