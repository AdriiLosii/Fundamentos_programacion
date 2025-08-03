//9.-Dados dos números enteros, registrados en las variables a y b, determinar su relación de orden.
//Utilizando solamente sentencias if (t�cnica no recomendable)�
#include <iostream>
using namespace std;
int main () 
{
//Se declaran las variables que utilizaremos
    int a, b;
/* Se piden los enteros a y b */
	cout << "Introducir dos enteros." << endl;
    cout << "a: "; cin >> a;
    cout << "b: "; cin >> b;
    /* Se averigua la relaci�n de orden, usando solamente sentencias if */
    if (a > b)
        cout << "a > b, ya que " << a << " > " << b << endl;
    if (a < b)
        cout << "a < b, ya que " << a << " < " << b << endl;
    if (a == b)
        cout << "a = b, ya que " << a << " = " << b << endl;
    cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
    return 0;
}

