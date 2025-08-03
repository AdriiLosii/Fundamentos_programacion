#include <iostream>
using namespace std;
int main () {
  // Declaración de variables
  int  a, b, c;
  double potencia;
  // Lectura de datos a, c y b
  cout<< "Introduzca valor a --> ";
  cin >> a;    
  cout<< "Introduzca valor c --> ";
  cin >> c;    
  cout<< "Introduzca valor b --> ";
  cin >> b;    
// IMPORTANTE LA INICIALIZACION DE potencia
  potencia = 1;
  for (int i =1; i<=c; i++)
      potencia *= a; // Equivalente a potencia = potencia * a;
            
  // Estructura condicional
  if (potencia > b) 
// a^c es mayor que b
  cout << potencia <<" es mayor que b " << b << endl;
  else 
    if (potencia < b) 
// a^c es menor que b
    cout << potencia <<" es menor que b "<< b << endl;
    else
      cout << potencia <<" es igual a b "<< b << endl;
   
   system("pause");
  return 0;
}

