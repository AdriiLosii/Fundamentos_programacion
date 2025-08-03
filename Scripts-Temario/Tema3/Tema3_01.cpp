//1.-Programa que lee dos números y dice si el primero es multiplo del segundo. 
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
    
	cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
	return 0;
}

