#include <iostream>
using namespace std;
int main () 
{
	// Declaración de variables
	int  a, b, c;
	double potencia=1.0;
	// Lectura de datos a y b
	cout<< "Introduzca valor para b --> ";
	cin >> b;    
	cout<< "Introduzca valor para a (base) --> ";
	cin >> a;    
	 /*OJO con la inicialización de: c (que será el valor del logaritmo que estamos buscando) potencia (que será el valor de a^c) */
	c=0;
	while (potencia<=b)
	{
		potencia = potencia *a;
		c++;
	}
	cout << "El logaritmo es: " << c-1 << endl;
	system("pause");
	return 0;
}

