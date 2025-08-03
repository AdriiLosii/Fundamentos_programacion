#include <iostream>
using namespace std;
bool esnumeroprimo (int );
int main () 
{
    int i, N;
  
    // Pide el limite N de calculo
    cout<<"N? ";
    cin>>N;

    cout<<"Numeros primos hasta el "<<N<<": "<<endl;
    // Comprueba si es primo cada numero hasta N
    for (i=1; i<=N; i++) 
        if (esnumeroprimo(i))
            cout<<i<<" ";
    cout<<endl;
    return 0;   
} // fin de main

// devuelve true si n es primo
bool esnumeroprimo (int n) 
{
    bool esprimo;
    int i=2;  // Primer divisor a comprobar
    esprimo=true;
// comprueba si i es divisor de n, para 1<i<n
    while (i<n) 
	{
        if (n%i==0)    // i es divisor -> n no es primo
            esprimo=false;
        i++;
    }
    return esprimo;  
} // fin de esnumeroprimo

