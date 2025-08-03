#include <iostream>
#include <cstring>
using namespace std; 
struct fecha 
{ 
	int dia; 
	int mes; 
	int anno; 
}; 
struct cuenta 
{ 
	int cuenta_no; 
	char nombre[80]; 
	double saldo; 
	struct fecha ultimo_pago; 
}; 
int main() 
{ 
	struct cuenta c1, c2; 
	//rellena la estructura c1
	c1.cuenta_no=2; 
	strcpy(c1.nombre, "Pepe"); 
	c1.saldo=100000; 
	c1.ultimo_pago.dia=12; 
	c1.ultimo_pago.mes=5; 
	c1.ultimo_pago.anno=1997; 
	//asignación de estructuras
	c2=c1; 
	cout<<"No. Cuenta "<< c2.cuenta_no<<endl;
	cout<<"Nombre "<<c2.nombre<<endl;
	cout<<"Saldo "<<c2.saldo<<endl;
	cout<<"Fecha de ultimo pago: "<<c2.ultimo_pago.dia<<"/"<<c2.ultimo_pago.mes<<"/"<<c2.ultimo_pago.anno; 
}

