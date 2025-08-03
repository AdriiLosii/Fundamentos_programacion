#include <iostream> 
#include <cstring> 
using namespace std;
#define NUMCAJAS 3 
typedef struct 
{ 
	char pieza[20]; 	/* Tipo de pieza. */ 
	int cantidad; 		/* Número de piezas.*/ 
	double precio_unitario;	/* Precio de cada pieza.*/ 
	char existe; 		/* Comprobar si el registro existe.*/
} registro_piezas;
int main() 
{ 
	registro_piezas cajas[NUMCAJAS]; int registro=0; 
	int i;
	do {
		/* Leer el nombre de la pieza. */
		cout<<"Nombre de la pieza => "; 
		cin>> cajas[registro].pieza; 
		/* Leer el número de piezas. */ 
		cout<<"Numero de piezas => "; 
		cin>> cajas[registro].cantidad;
		/* Leer el precio de cada pieza. */ 
		cout<<"Precio de cada pieza => "; 
		cin>>cajas[registro].precio_unitario; 
		/*Indicar que el registro tiene datos, V*/ 
		cajas[registro].existe='V'; 
		registro ++; 
	} while (registro < NUMCAJAS); 
	/* Imprimir la información. */ 
	for(registro=0; registro < NUMCAJAS; registro++) 
		if(cajas[registro].existe == 'V') 
		{
			cout<<"La caja "<< registro + 1 <<"  contiene:" <<endl; 
			cout<<"Pieza => "<<cajas[registro].pieza<<endl; 
			cout<<"Cantidad => "<<cajas[registro].cantidad<<endl; 
			cout<<"Precio unitario => "<<cajas[registro].precio_unitario<<endl;
		} 
	system ("pause");
	return 0;
} /*fin main*/
