#include <iostream>
using namespace std;
int main()
{
 //Le doy el valor a la constante PI
 const float PI = 3.141592;
 float radio;
 //Me piden el radio del círculo
 cout << "Introduzca el radio del círculo: ";
 cin >> radio;
 //Calculo el área del circulo
 float area = PI * radio + radio;
 //Calculo el perímetro del círculo
 float perimetro = 2 * PI * radio;
 //Imprimo los resultados (área y perímetro)
 cout << "El área del círculo es: " << area << endl;
 cout << "El perímetro es: " << perimetro << endl;
 cin.get(); cin.get();
 return 0;
} 
