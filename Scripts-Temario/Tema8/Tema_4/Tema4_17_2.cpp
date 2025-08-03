#include <iostream>
#include <iomanip>
using namespace std;
int contarcifras(int);
bool esnumeroprimo (int );

int main () {
    int i, N, cont_primos = 1;
    const int num_columnas = 12;
  
    cout<<"N? ";
    cin>>N;

    cout<<"Numeros primos hasta el "<<N<<":\n";
    int ancho=contarcifras(N);
    cout<<setw(ancho)<<"2"<<" ";
    for (i=3; i<=N; i+=2) 
	{
        if (esnumeroprimo (i)) 
		{                             
            cout<<setw(ancho)<<i<<" ";
            cont_primos++;
			/* si el numero de primos escrito es multiplo del numero de columnas pasa a la linea siguiente*/
			if (cont_primos%num_columnas==0)
                cout<<endl;
        }
    }    cout<<endl;
     system("pause");
    return 0;   
} // fin de main

// devuelve true si n es primo
bool esnumeroprimo (int n) 
{
    int i;
    for (i=2; i*i<=n; i++)
            if (n%i==0)
                return false;

    return true;  
} // fin de esnumeroprimo
int contarcifras(int n)
{
	int c=0;
	while(n>0)
	{
		n=n/10;
		c++;
	}
	return c;
}

