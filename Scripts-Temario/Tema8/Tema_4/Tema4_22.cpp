#include <iostream>
using namespace std;
void pinta (int);
int main()
{
int n;
    do {
        cout << "Introduce la altura: un entero entre 1 y 40: ";
        cin >> n;
    } while ( n < 0 || n > 40 );
    pinta(n);

system("pause");
return 0;
}
void pinta (int h)
{
	for(int i=1; i<=h; i++) 
    {
        for (int j=1; j<=h-i; j++)
            cout << " ";
        for (int j=1; j<=2*i-1; j++) 
            cout << "*";
        cout<<"     ";
        for (int j=1; j<=2*(h-i)+1; j++)
            cout << "*";
        cout << endl;
    }
}

