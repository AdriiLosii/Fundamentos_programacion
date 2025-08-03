#include <iostream>
using namespace std; 
int cifras_posicion(int ,int &);
int main(void)
{
	int numero,numcifras,posmaxima=0;
	cout <<"Introduce un numero entero: ";
	cin>>numero; 
	numcifras=cifras_posicion(numero,posmaxima);      
	cout<<numero <<" tiene "<<numcifras<<" cifras y la máxima esta en la posición "<<posmaxima<<endl; 
	system("pause");
	return 0;
}
/*Se le pasa un número como parámetro
Devuelve el numero de cifras y la posición de la cifra máxima. Se considera que la primera posición por la derecha es la 0 */

int cifras_posicion(int numero,int &pos)
{
   int maximo=0;
   int cont=0;
   int posicion=0;
   
   if (numero==0)        
     return 1;
     
   while(numero>0)
   {
      if(numero%10>maximo)
	{
         maximo=numero%10;
         pos=posicion;
    }
      numero=numero/10;
      posicion++;
      cont++;
   }
return cont;
}

