#include<iostream>
using namespace std;
int main()
{
 int a, b;
 //Vamos a sumar dos números
 //Primero me piden el primer número que lo almaceno en la variable a
 cout << "El primer número es:" << endl;
 cin >> a;
 //Luego me piden el segundo número que lo almaceno en la variable b
 cout << "El segundo número es:" << endl;
 cin >> b;
 //Ahora los sumo y su resultado lo almaceno en la variable s
 int s=a+b;
 //Ahora imprimo por pantalla el resultado
 cout << "La suma es: " << s <<endl;
 //Lo imprimo también así
 cout << "Sumo los números y sale: " << a+b << endl;
 //Fin del programa

cin.get(); cin.get();
return 0;
}
