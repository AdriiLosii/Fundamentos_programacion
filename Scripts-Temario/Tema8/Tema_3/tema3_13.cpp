#include <iostream>
using namespace std;
int main ()
{
	//Se declaran las variables que utilizaremos
	int a, b, c;
	/* Se piden los lados del triángulo */
		cout << "Introducir los lados a, b y c." << endl;
		cout << "a: "; cin >> a;
		cout << "b: "; cin >> b;
		cout << "c: "; cin >> c;
	/* Usando sentencias if-else, y comparando solamente  por desigual, averiguamos si el triángulo es equilátero, isósceles o escaleno.*/
	if(a!=b)
		if (b!=c)
			if (a!=c)
				cout <<"El triangulo es escaleno" << endl;
        	else //a==c
          		cout << "El triangulo es isosceles" << endl; 
      	else  //b==c
        	cout << "El triangulo es isosceles" << endl;
    else  //a==b
      if (b!=c)
        cout << "El triangulo es isosceles" << endl;
      else //a==b y b==c
        cout << "El triangulo es equilatero" << endl; 
    system("pause");     
    return 0;
}

