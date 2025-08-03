#include <iostream>
using namespace std;
int main() 
{
// La relación entre las temperaturas centigradas y fahrenheit es C/100=(F-32)/180  
	const double F1=32;	/* Constante */
	const double F2=180;	/* Constante */
	const double C1=100;	/* Constante */
	double C, F;		/* Variable  */ 
	cout << "Introduce una temperatura en grados centígrados: ";
	cin >> C;
	F=C/C1*F2+F1;
	cout << "La temperatura en grados fahrenheit es ";
	cout << F << endl;
	system("pause");	
	return 0;
}

