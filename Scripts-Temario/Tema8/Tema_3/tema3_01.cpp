#include <iostream>
using namespace std;
int main()
{
	int numero1,numero2;
	cout<<"Introducir dos numeros:";
	cin>>numero1>>numero2;;
	if (numero1%numero2==0)
		cout<<"El "<<numero1<<" es multiplo de "<<numero2<<endl;
	else
		cout<<"El "<<numero1<<" no es multiplo de "<<numero2<<endl;
	system("PAUSE");
	return 0;
}

