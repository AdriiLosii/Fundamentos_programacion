#include <iostream>
using namespace std;
int main()
{
	int N,suma,i=1;
	cout<<"introducir un numero:";
	cin>>N;
	suma=0;
	while(i<=N)
	{
		suma=suma+i;
		i++;
	}
	cout<<"El valor de la suma desde 1 hasta "<<N<<" es:"<<suma<<endl;
	system("PAUSE");
	return 0;
}

