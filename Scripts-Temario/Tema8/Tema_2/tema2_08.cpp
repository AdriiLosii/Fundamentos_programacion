#include <iostream>
#include <cstdlib>
using namespace std;
int main()
{
	int a=1,b=2,c=3;
	cout << a + b * c << endl;
	cout << (a + b) *c << endl;
	a = 1; b = 2;
	a = b = a += b * 3;
	cout << a << ' ' << b << endl;
	a = 1; b = 2;
	a = b = (a += b) * 3;
	cout << a << ' ' << b << endl;
	a = 1; b = 2; c = 3;
	cout << a + b % c + c / b * c - b * b + a * b * c % a << endl;
	system("PAUSE");
	return 0;
}

