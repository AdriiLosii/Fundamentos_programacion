#include <iostream>
using namespace std;
int main () 
{
	//Se declaran las variables que utilizaremos
	int mult, multdor, i, producto =0;
	/* Se piden los operandos */
	cout << "Introducir el multiplicando y el multiplicador." << endl;
	cout<<"Multiplicando: ";   
	cin >> mult;
	cout<<"Multiplicador: ";    
	cin >> multdor;
	// Utilizando un for realizamos el producto
	for (i=0;i<multdor;i++)
	        producto += mult;
	cout << "El producto es:   " << producto << endl;
	system("pause");
	return 0;
}

