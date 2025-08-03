#include <iostream>
using namespace std;
int main()
{ 
	char letra;
	cout<<"Introduzca una letra:";
	cin>>letra;
	switch (letra)
	{
		case 'a':case 'A':
		case 'e':case 'E':
		case 'i':case 'I':
		case 'o':case 'O':
		case 'u':case 'U':
		cout<<"Vocal "<<letra<<endl;
		break;
		default:
		cout<<"Consonante "<<letra<<endl;
	}
	system("PAUSE");
	return 0;
}

