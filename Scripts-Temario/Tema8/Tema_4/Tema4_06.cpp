#include <iostream>
#include <cmath>
using namespace std;
void explicacion(void);
bool cuadrado_perfecto(int);
int main()
{
    int n;
    bool perfecto;
    explicacion();
    cin>>n;
	perfecto=cuadrado_perfecto(n);
    if(perfecto)
       cout<<n<<" es cuadrado perfecto."<<endl;
    else
       cout<<n<<" no es cuadrado perfecto."<<endl;
system("PAUSE");
return 0;
}//fin del main()

void explicacion(void)
{
    cout<<"Este programa dice si un numero es cuadrado perfecto."<<endl;
	cout<<"Introduzca un numero:"<<endl;
}//fin de explicacion()

bool cuadrado_perfecto(int x)
{
    int raiz;
    bool perfecto;
    raiz=(int)sqrt(x);
    if (x==raiz*raiz) 
       perfecto= true;
    else 
         perfecto= false;
    return perfecto;
}//fin de cuadrado_perfecto()

