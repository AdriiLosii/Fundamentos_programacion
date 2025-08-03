#include <iostream>
using namespace std;
int main() 
{
	int a, b, c, d;
	cout << "Introduce 4 números enteros " << endl;
	//Aqui debes ejecutar la orden para almacenar los cuatro valores en las variables a, b, c, d.
	cin >> a >> b >> c >> d;
	double res=0;
	res= a+b / c-d;
	cout << "El resultado de esta operación es" << res << endl;
	res= a+ (b/c) -d;
	cout << "El resultado de esta operación es" << res << endl;
	res= (a+b)/(c-d);
	cout << "El resultado de esta operación es" << res << endl;
	system("pause");
	return 0;	
}

