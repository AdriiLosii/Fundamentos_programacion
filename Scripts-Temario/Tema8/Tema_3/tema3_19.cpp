#include <iostream>
using namespace std;
int main () {
//Se declaran las variables que utilizaremos
	int D, d, cociente = 0;   
//Es importante inicializar a 0 el cociente.
    /* Se piden los operandos */
	cout << "Introducir el dividendo y el divisor." << endl;
	cout << "Dividendo: ";   
	cin >> D;
    cout << "Divisor: ";        
	cin >> d;
        
    /** Utilizando un while realizamos la división **/
    while (D >= d) 
	{
      cociente++;
      D -= d;   //El resto queda en el dividendo
    }
    cout << "El cociente es:\t" << cociente << endl;
    cout << "y el resto es:\t" << D << endl;
	system("pause");
    return 0;
}

