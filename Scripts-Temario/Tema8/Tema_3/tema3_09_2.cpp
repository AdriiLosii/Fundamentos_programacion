//Utilizando solamente sentencias if-else(técnica recomendable)
#include <iostream>
using namespace std;
int main() 
{
    //Se declaran las variables que utilizaremos
    int a, b;
    /* Se piden los enteros a y b */
	cout << "Introducir dos enteros." << endl;
    cout << "a: "; cin >> a;
    cout << "b: "; cin >> b;
    /* Se averigua la relación de orden, usando solamente dos sentencias if-else */
    if (a > b)
        cout << "a > b, ya que " << a << " > " << b << endl;
    else
      if (a < b)
        cout << "a < b, ya que " << a << " < " << b << endl;
      else
        cout << "a = b, ya que " << a << " = " << b << endl;
    system("pause"); 
    return 0;
}

