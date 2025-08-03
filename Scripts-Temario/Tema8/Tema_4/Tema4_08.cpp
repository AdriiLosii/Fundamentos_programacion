#include <iostream>
using namespace std; 
double factorial(int);
double combina(int, int );

int main(void)
{
    int numero1,numero2;
    double comb;
   do
   {
     cout <<"Introduce dos numeros para determinar su combinatorio: ";
     cin>>numero1>>numero2; 
   } while (numero1<0|| numero2<0||numero1<numero2);
   
   comb=combina(numero1,numero2);
       
   cout<<"El combinatorio de "<< numero1 <<" sobre "<<numero2<<" es "<<comb<<endl; 
   system("pause");
   return 0;
}
/* Calcula y devuelve el factorial de un número entero positivo que se le pase como parámetro*/
double factorial(int numero){
   double int f=1;

   for(int i=1;i<=numero;i++)
      f=f*i;
   return f;
}
/*calcula y devuelve el numero combinatorio m sobre n*/
double combina(int m, int n)
{
    return factorial(m)/factorial(n)/factorial(m-n);
} 

