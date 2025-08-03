#include <iostream>
using namespace std;
int main () 
{
    //Se declaran las variables que utilizaremos
    double a, b;
    char op;
    /* Se piden los operandos a y b, y el operador */
	cout << "Introducir el primer operando." << endl;
    cout << "a: ";   cin >> a;
    cout << "Introducir el operador (+,-,x,/)." << endl;
    cout << "op: ";   cin >> op;
    cout << "Introducir el segundo operando." << endl;
    cout << "b: ";   cin >> b;
     //Se realiza la operación aritmética, usando solamente sentencias if-else 
    if(op=='+') cout<<"a + b = "<<a<<" + "<<b<<" = "<<a+b<<endl;
		else if(op=='-') cout<<"a - b = "<<a<<" - "<<b<<" = "<<a-b<<endl;
			else if(op == 'x') cout<<"a x b = "<<a<<" x "<<b<<" = "<<a*b<<endl;
				else if(op == '/')
						if(b!=0)cout<<"a/b = "<<a<<"/"<<b<<" = "<<a/b<<endl;
						else //b==0 
							cout<<" no se puede dividir por 0 "; 
					else //op no valido */
						cout<<"Error en el operador";  
    return 0;
} //fin main()

