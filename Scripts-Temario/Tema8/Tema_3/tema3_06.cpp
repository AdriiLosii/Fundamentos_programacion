#include <iostream>
using namespace std;
int main () {
// Declaración de variables  
  int tmp, a, b;
// Lectura de datos a y b
  cout<< "Introduzca valor para a --> ";
  cin >> a;
  cout <<endl<< "Introduzca valor para b --> ";
  cin >> b;
// IMPORTANTE: INCIALICIZACIÓN DE tmp para que entre en el bucle while
  cout <<endl<< "Introduzca un nuevo valor para tmp --> ";
  cin >> tmp;
  while (tmp < a) 
	{    
	// Estructura condicional
		if (tmp < a)
		      b=b+1;  // Equivalente a b++;
		else  b=b-1; // Equivalente a b--;
		cout <<endl<< "Introduzca un nuevo valor para tmp --> ";
		cin >> tmp;   
	}
 // Visualización de resultados
 cout <<endl<<"Los valores finales son tmp--> "<<tmp<<", a --> "<< a<<" y b --> "<<b<<endl;
    system("pause");
    return 0;
}

