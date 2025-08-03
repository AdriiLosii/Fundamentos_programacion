#include <iostream>
#include <cmath>
using namespace std;

bool cuadrado_perfecto(int);
int main()
{
    int n;
    cout<<"Este programa dice si un numero es cuadrado perfecto."<<endl;
	cout<<"Introduzca un numero:"<<endl;
    cin>>n;
    if(cuadrado_perfecto(n))
       cout<<n<<" es cuadrado perfecto."<<endl;
    else
       cout<<n<<" no es cuadrado perfecto."<<endl;
system("PAUSE");
return 0;
}//fin del main()

bool cuadrado_perfecto(int x)
{
    int raiz;
    raiz=(int)sqrt(x);
    if (x==raiz*raiz) 
       return true;
    else 
         return false;
}//fin de cuadrado_perfecto()

