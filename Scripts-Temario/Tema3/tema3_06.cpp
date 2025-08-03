/*3.-Programa que lea tres números enteros (tmp, b y c). Si tmp es menor que b, entonces incrementar c 
en una unidad, sino si tmp es mayor que b entonces decrementar c en una unidad. 
Finalmente, visualizar todos los valores.*/

#include <iostream>
using namespace std;
int main () 
{
	// Declaraci�n de variables
	int tmp, b, c;
	// Lectura de datos
	cout<< "Introduzca valor para tmp --> ";
	cin >> tmp;    
	cout<<endl<< "Introduzca valor para b --> ";
	cin >> b;    
	cout <<endl << "Introduzca valor para c --> ";
	cin >> c;    
	// Estructura condicional
	if (tmp < b)
	    c=c+1; // Equivalente a c++;
	  else 
	 if (tmp > b)
	   c=c-1; // Equivalente a c--;
	          
	   // Visualizaci�n de resultados
	cout <<endl<<"Los valores finales son tmp--> "<<tmp<<", b --> "<<b<<" y c --> "<<c<<endl;
	    
    cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
	 return 0;
}

