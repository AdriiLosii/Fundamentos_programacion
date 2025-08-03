#include <iostream>
using namespace std;
int main () 
{
//Se declaran las variables que utilizaremos
    int  a, b, c;
	/* Se piden los lados del triángulo */
    cout << "Introducir los lados a, b y c." << endl;
    cout << "a: ";   cin >> a;
    cout << "b: ";   cin >> b;
    cout << "c: ";   cin >> c;
    
/* Usando dos sentencias if-else y operadores lógicos,  averiguamos si el triángulo es equilátero, isósceles o escaleno.  */
    if ((a == b) && (b == c))  //triangulo equilátero
       cout << "El triangulo es equilatero" << endl;
    else
       if ((a == b) || (a == c) || (b == c))  
//triángulo isósceles
          cout << "El triangulo es isosceles" << endl;
      else
         cout << "El triangulo es escaleno" << endl;
	system("pause");                  
    return 0;
}

