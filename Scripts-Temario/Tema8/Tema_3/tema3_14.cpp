#include <iostream>
using namespace std;
int main()
{
	int N,suma,i=2;
	cout<<"introducir un numero mayor que 0:";
	cin>>N;
	suma=0;
	while(i<=N)
	{
		suma=suma+i;
		i+=2;
	}
	cout<<"El valor de la suma de los pares menores o iguales que "<<N<<" es:"<<suma<<endl;
system("PAUSE");
return 0;
}

