#include <iostream>
using namespace std;
bool esnumeroprimo (int); 
// Prototipo
int main () {
    int i, N;
    cout<<"N? ";   
    cin>>N;
    cout<<"Numeros primos hasta "<<N<<": "<<endl;
    for (i=1; i<=N; i+=2) 
        if (esnumeroprimo(i))
            cout<<i<<" ";
        cout<<endl;
    return 0;   
} // fin de main

// devuelve true si n es primo
bool esnumeroprimo (int n) 
{
    bool esprimo;
    int i=2;
    esprimo=true;
    if (n==1)     // el 1 no se considera primo
        esprimo=false;
    else 
	{
// Comprueba si i es divisor hasta raiz de n, y mientras no encuentre un divisor
        while ((i*i<=n) && (esprimo)) 
		{
            if (n%i==0)
                esprimo=false;
            i++;
        }
    }
    return esprimo;  
} // fin de esnumeroprimo

