#include <iostream>
#define AnchoTerm 80
using namespace std;
int numerocifras (int );
bool esnumeroprimo (int );
int main () 
{
    int i,n,nprimos;
    int Max_primo;
    int nespblan, numcol, carporcol;
    cout<<"Primos hasta? ";
    cin>>Max_primo;
    
	// calcula el ancho de columna a partir del ancho del maximo primo
    carporcol = numerocifras (Max_primo) + 1;
	// calcula el numero de columnas que caben en la pantalla  
    numcol=(AnchoTerm-1)/carporcol;
    
    nprimos=0;
    cout<<endl<<" --- NUMEROS PRIMOS HASTA "<<Max_primo<<" ---";
	cout<<endl<<endl;
	for(n=1;n<=Max_primo;n++) 

	if (esnumeroprimo(n)) 
	{
	nespblan=carporcol-numerocifras(n);
	// escribe " " delante del numero hasta completar el ancho de columna  
	for(int col=1;col<=nespblan;col++)
                cout<<" ";
 	cout<<n;
 	nprimos++;
	// si el numero de primos escrito es multiplo del numero de columnas
	// pasa a la linea siguiente
    if (nprimos%numcol==0)
                cout<<endl;
	}
	cout<<endl<<endl;
    system("pause");
    return 0;
} // fin de main
// devuelve el numero de cifras de un numero entero
int numerocifras (int n) 
{
    int ncifras=0;
    while (n>0)  
	{
        n=n/10;
        ncifras++;
    }
    return ncifras;
} // fin de numerocifras

// devuelve true si n es primo
bool esnumeroprimo (int n) 
{
    int i;
    
    if (n==1)
      return false;
  	else 
     for (i=2;  i*i<=n;  i++)
        if (n%i==0)
                return false;
	return true;  
} // fin de esnumeroprimo

