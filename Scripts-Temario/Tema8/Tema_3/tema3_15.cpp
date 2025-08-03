#include <iostream>
using namespace std;
int main()
{
	int N;
	do
	{
		system("cls");
		cout<<"Introducir un numero (cero para acabar)";
		cin>>N;
		if (N!=0)
		{
			if (N%2==0)
				cout<<"El numero "<<N<<" es par"<<endl;
			else
				cout<<"El numero "<<N<<" es impar"<<endl;
			system("PAUSE");
		}
	} while (N!=0);
	system("PAUSE");
	return 0;
}

