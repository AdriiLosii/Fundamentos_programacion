#include <iostream>
using namespace std;
int main () {
//Se declaran las variables que utilizaremos
    int D, d, cociente;
    char respuesta;
    do {
    	do{
    		system("cls");
	     	// Se piden los valores dividendo y divisor
	    	cout << "\n\nIntroducir el dividendo y el divisor.\n";
	    	cout << "Dividendo: ";   
			cin >> D;
	    	cout << "Divisor: ";        
			cin >> d;
		}while (D<d);//se validan D y d para que D>=d

		cociente = 0;   //Se ha de inicializar para cada división.
	    //Utilizando un while realizamos la división
	  	while (D >= d) 
		{
	      cociente++;
	      D -= d;   
		//El resto queda en el dividendo
	   	}
		cout << "El cociente es:\t" << cociente << endl;
		cout << "y el resto es:\t" << D << endl;
		cout << endl << endl << "Quiere realizar otra division? (s/n):  ";
	    cin >> respuesta;
	} while ((respuesta == 's') || (respuesta == 'S'));
	system("pause");
    return 0;
}

