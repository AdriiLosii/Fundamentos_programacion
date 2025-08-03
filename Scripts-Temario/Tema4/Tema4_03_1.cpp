/*18.-Número perfecto es aquel que es igual a la suma de sus divisores. Construir un programa que, 
usando una función que determine si un número es perfecto, devuelva los números perfectos hasta un 
valor constante en el programa (p. ej. 10000).
*/

#include <iostream>
#define MaxNum 100000
using namespace std;
bool esperfecto (int );
int main () 
{
	int numero;
		
	for(numero=1; numero<MaxNum; numero++) 
	 if (esperfecto(numero)) 
	   cout<<numero<<endl;
	system("pause");      
	return 0;  
}

// Devuelve �true� si la suma de divisores de n es n
bool esperfecto (int n)
{
    int  i, suma=0;
    
	// Busca divisores desde 1 hasta n/2 y los suma
    for(i=1;i<=n/2;i++) 
      if(n%i==0) suma+=i;
    return (suma == n);  
} // fin de esperfecto

