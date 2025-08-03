/*7.-Calcular las raíces de una ecuación de 2º grado con una incógnita, Ax2+Bx+C=0, 
dados sus coeficientes.*/

#include <iostream>
#include <cmath>
using namespace std;

int main () 
{
    double a,b,c,x1,x2;
    double raiz;

    cout << "Introduzca los coeficientes de la ecuacion Ax2 + Bx + C = 0" << endl;
    cout << "A? ";
    cin >> a;
    cout << "B? ";
    cin >> b;
    cout << "C? ";
    cin >> c;

    raiz=b*b-4*a*c;
    x1=(-b+sqrt(raiz))/(2*a);
    x2=(-b-sqrt(raiz))/(2*a);

    cout << "Soluciones:   X1=" << x1 << "  y  X2=" << x2 << endl;
    cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
    return 0;
}

