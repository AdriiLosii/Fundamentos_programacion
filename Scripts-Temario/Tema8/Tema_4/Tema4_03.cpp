#include <iostream>
using namespace std;
  int ValorAbsoluto( int y ); //prototipo función
int main() 
{  
   	int x;
	cout<<" Escribe el valor de x: ";
   	cin>>x;
   	cout<<"el valor absoluto de "<< x<<" es  "<<ValorAbsoluto(x)<<endl;
}
/* DEFINICIÓN DE LA FUNCIÓN ValorAbsoluto */

int ValorAbsoluto( int y )
{
// Necesita: un numero entero
// Devuelve: su valor absoluto	
	if(y<0) return -y;
   	else return  y;
}

