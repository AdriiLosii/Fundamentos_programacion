#include <iostream>
using namespace std;
int main () 
{
	//Se declaran las variables que utilizaremos
	double a, b;
	char op;
	/* Se piden los operandos x e y, y el operador */
	cout << "Introducir el primer operando." << endl;
	cout << "a: ";   cin >> a;
	cout << "Introducir el operador (+, -, x, /)."<< endl;
	cout << "op: ";  cin >> op;
	cout << "Introducir el segundo operando."<< endl;
	cout << "b: ";   cin >> b;
	/* Se realiza la operaci�n aritm�tica, usando solamente sentencias if-else */
	switch (op)
	{
		case '+':
		   cout << "a + b = " << a << " + " << b << " = " << a + b << endl;
		   break;
		case '-':
		   cout << "a-b=" <<a << "-" <<b<<"=" <<a-b << endl;
		   break;
	   case 'x':
		   cout << "a x b = " << a << " x " << b << " = " << a * b << endl;
		   break;
	   case '/':
		if(b!=0) cout << "a/b = " << a << "/" << b << " = " << a/b << endl;
		else //b==0
		   cout<<" no se puede dividir por 0 ";
		   break;
	   default:
		   cout <<"No introdujiste un operador valido" << endl;
	}
	cin.get();
    cin.get();
    //system("PAUSE");
    /* o bien
    cout<<"Pulsar Enter para finalizar";
	  cin.ignore().get();
    */
	return 0;
} //fin main()

