#include <iostream>
using namespace std;
int main()
{ int num;
	cout<<"Introduzca un numero del 1 al 7: ";
	cin>>num;
	switch (num)
	{
		case 1:cout<<"Lunes";break;
		case 2:cout<<"Martes";break;
		case 3:cout<<"Miercoles";break;
		case 4:cout<<"Jueves";break;
		case 5:cout<<"Viernes";break;
		case 6:cout<<"Sabado";break;
		case 7:cout<<"Domingo";break;
		default:
		cout<<"No es un numero entre 1 y 7"<<endl;
	}
	cout<<endl;
	system("PAUSE");
	return 0;
}

