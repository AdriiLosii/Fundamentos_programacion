#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;
double Aleatorio(void);
int main()
{
	cout <<"Numero aleatorio entre [0..1] "<<Aleatorio()<<endl;
	system("pause"); 
	return 0;
}
double Aleatorio(void)
//Necesita: nada
//Devuelve: un número aleatorio entre 0 y 1 
{
   	//srand (time(NULL));
   	srand (getpid());
	double valor=rand();
	return valor/RAND_MAX;
}

