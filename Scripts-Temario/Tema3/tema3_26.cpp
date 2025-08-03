//14.-Programa que lee un número N>0 y calcula la suma de los numeros menores que N

#include <iostream>
using namespace std;
int main()
{
	int N,suma,i=1;
	cout<<"introducir un numero mayor que 0:";
	cin>>N;
	suma=0;
	while(i<=N)
	{
		suma=suma+i;
		i+=1;
	}
	cout<<"El valor de la suma de los pares menores o iguales que "<<N<<" es:"<<suma<<endl;
cin.get();
cin.get();
//system("PAUSE");
/* o bien
cout<<"Pulsar Enter para finalizar";
	cin.ignore().get();
*/
return 0;
}

