#include <iostream>
using namespace std;
int main()
{ 
	int N, suma, j;
	do{
		system("cls");
		cout<<"Introduzca N: (0 para acabar))"<<endl; 
		cin>>N;
		suma = 0;
		for (j=0;j<=N;j++)
			suma=suma+j;
		if (N!=0) cout<<"1+2+...+N=  "<<suma<<endl;
		system("pause");
	} while(N!=0);
	return 0;
}

