#include<iostream>
#include<cmath>
using namespace std;
void leer(double &,double &); /*Prototipo de la funcion*/
double hipotenusa(double,double); /*Prototipo de la funcion*/
int main()
{  double a,b;
   leer(a,b);
   cout<<"El valor de la hipotenusa del triangulo rectangulo de lados "<<a<<" y "<<b<<" es "<<hipotenusa(a,b) <<endl;
	system("pause");
	return 0;
}
void leer(double &x, double &y) /*Funcion*/
{
    cout<<"Escribe los valores de los catetos: "<<endl; 
    cin>>x>>y;
}
double hipotenusa(double a,double b) /*Funcion*/
{
     double hipo;
     hipo=sqrt(a*a+b*b);
     return hipo;
}

