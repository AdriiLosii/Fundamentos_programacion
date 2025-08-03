#include <iostream>
using namespace std;
int numcifras(int);
int comprueba(int,int);

int main(void)
{
   int numero,ncifras;
   numero=comprueba(10,10000000);   
   ncifras=numcifras(numero);
   cout<<numero <<" tiene "<<ncifras<<" cifras "<<endl; 
   system("pause");
   return 0;
}
/*Lee desde teclado un número entero comprendido entre dos valores enteros recibidos como parámetros. Devuelve el número leído*/
int comprueba(int a,int b){
   int numero;
   do{
      cout <<"Dame un numero entre "<<a<<" y "<<b<<":";
      cin >>numero;
      if (numero<a || numero>b)
         cout <<"El numero esta fuera del rango valido "<<endl;
   }while(numero<a || numero>b);
   return numero;
}
/*Se le pasa un números entero como argumento. Devuelve el número de cifras de dicho número*/
int numcifras(int numero)
{
   int cont=0;
   if (numero==0)
     return 1;
   while(numero!=0){
      numero=numero/10;
      cont++;
   }
   return cont;
}
