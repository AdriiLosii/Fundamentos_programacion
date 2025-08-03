#include <iostream>
using namespace std;
int Maximo (int,int);   /* prototipo de funcion */
int main()
{ 
	int a,b;
	cout<<"Dame los dos valores enteros ";
	cin>>a>>b;
	cout<<"El maximo es: "<<Maximo(a,b)<<endl;
	system("pause"); 
	return 0;
}
int Maximo(int x,int y) 
{ /* definicion de la funcion */
	if ( x > y )    return x;
	else            return y; 
}

