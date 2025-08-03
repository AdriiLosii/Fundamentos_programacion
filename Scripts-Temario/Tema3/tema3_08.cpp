#include <iostream>
#include <cmath>

using namespace std;

int main () 
{
		double a,b,c,x1,x2;
		double raiz;

		cout << "Introduzca los coeficientes de la ecuacion Ax2 + Bx + C = 0" << endl;

		cout << "A? ";cin >> a;
		cout << "B? ";cin >>b ;
		cout << "C? ";cin >> c;
	 if (a!=0) {
		  raiz=b*b-4*a*c;
		  if (raiz<0)
			cout << "Ecuacion sin soluciones reales!" << endl;
		   else {
			 x1=(-b+sqrt(raiz))/(2*a);
			 x2=(-b-sqrt(raiz))/(2*a);
			 cout << "X1=" << x1 << "  y X2=" << x2 << endl;
		   }
		}
		else {//a==0
		   if (b!=0) {
			  x1=-c/b;
			  cout << "Ecuaci�n de 1er grado Bx + C = 0" << endl;
			  cout << "Solucion unica: X1=" << x1 << endl;
			}
			else //a==b==0
			   cout << "No es una ecuacion!!" << endl;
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

