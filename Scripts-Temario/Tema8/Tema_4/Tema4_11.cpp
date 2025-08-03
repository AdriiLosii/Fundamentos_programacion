#include <iostream>
using namespace std; 

void intercambia(int &,int &);
int main(void)
{
   int numero1,numero2;
   cout <<"Introduce dos numeros enteros: ";  cin>>numero1>>numero2; 
   intercambia(numero1,numero2);
   cout<<numero1<<" y "<<numero2 <<endl;
   system("pause");
   return 0;
}
void intercambia(int &a,int &b)
{
   int aux;
   aux=a;
   a=b;
   b=aux;}

