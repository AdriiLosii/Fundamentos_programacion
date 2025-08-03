#include <iostream>
using namespace std;
int main () 
{
/*Se declaran las variables que utilizaremos*/
    //Se declaran las variables que utilizaremos
    int a, b;
    /* Se piden los enteros a y b */
	cout << "Introducir dos enteros." << endl;
    cout << "a: "; cin >> a;
    cout << "b: "; cin >> b;
/* Se averigua la relaci�n de orden, usando solamente dos sentencias if-else */
    if (a > b) {
       cout << "a > b, ya que "; 
       cout << a << " > " << b << endl;
    }
    else
      if (a < b) {
        cout << "a < b, ya que";
        cout << a << " < " << b << endl;
      }
      else {
        cout << "a = b, ya que";
        cout << a << " = " << b << endl;
      }
    cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
    return 0;
}

