#include <iostream>
using namespace std;
#define HECT 10000
int main () 
{
	int respuesta, cont = 0;
    do {
	    /*Se formula la pregunta y se pide la respuesta*/
	    cout << "Cuantos metros cuadrados tiene una hectarea?" << endl;
	    cout << "Respuesta: ";   
	    cin >> respuesta;
		// Se verifica la respuesta 
	    if (respuesta != HECT)
	    	cout << "La respuesta es incorrecta" << endl;
	    else 
		    cout << "Correcto!" << endl;
    } while (++cont < 5 and respuesta!=HECT);
    if (cont == 5 and respuesta!=HECT)
    	cout << "Está claro que no eres terrateniente. Los tiestos de la ventana no cuentan" << endl;
    system("pause");
	return 0;
}

