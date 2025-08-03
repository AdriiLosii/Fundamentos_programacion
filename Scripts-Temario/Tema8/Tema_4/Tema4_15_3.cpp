#include <iostream>
using namespace std;
bool esnumeroprimo (int );

int main () {
    int i, N;
    // Pide el número Tope de la lista
    cout<<"N? ";
    cin>>N;
    cout<<"Numeros primos hasta el "<<N<<": \n2 ";
    /*Comprueba desde 3 al Tope si es primo, solo los impares*/
    for (i=3; i<=N; i+=2) 
        if (esnumeroprimo(i))
            cout<<i<<" ";
    cout<<endl;
    return 0;   
} // fin de main
// devuelve true si n es primo
bool esnumeroprimo (int n) 
{
    int i=2;
	while (i*i<=n) 
	{
            if (n%i==0)       
	// Si encuentra un divisor
                return false; 
	// termina y devuelve “false”
            i++;
    }
    return true;  // No encontró divisores: devuelve “true”
} // fin de esnumeroprimo

