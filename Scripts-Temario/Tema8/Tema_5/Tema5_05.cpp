#include <iostream>
using namespace std;
#define MAX_TAM 10
void leer_vector(int vector[]); 
double media_vector(int vector[]); 
int main() 
{ 
	int v_numeros[MAX_TAM]; 
	double media; 
	leer_vector(v_numeros); 
	media = media_vector(v_numeros); 
	cout<<"La media es "<<media<<endl;
	system("PAUSE"); 
	return 0;
}

void leer_vector(int vector[]) 
{ 
	int j; 
	for(j=0;j<MAX_TAM;j++) 
	 { 
		cout<<"Elemento: ["<<j<<"] "; 
		cin>> vector[j]; 
 	} 
}

double media_vector(int vector[]) 
{ 
	int j; 
	double media = 0; 
	for(j=0;j<MAX_TAM;j++) 
		media = media + vector[j]; 
	return(media/MAX_TAM); 
} 

