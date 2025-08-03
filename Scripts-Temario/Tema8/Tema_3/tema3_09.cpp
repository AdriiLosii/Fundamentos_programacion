//Utilizando solamente sentencias if (técnica no recomendable) 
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
    /* Se averigua la relación de orden, usando solamente sentencias if */
    if (a > b)
        cout << "a > b, ya que " << a << " > " << b << endl;
    if (a < b)
        cout << "a < b, ya que " << a << " < " << b << endl;
    if (a == b)
        cout << "a = b, ya que " << a << " = " << b << endl;
     system("pause");
    return 0;
}

