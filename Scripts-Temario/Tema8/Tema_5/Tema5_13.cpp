#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;
void genera_alea(int datos[],int);
void muestra(int datos[],int);
void intercambia(int &,int &);
void ordena(int datos[],int);

int main() 
{
	  const int TAM=100;
	  int mivector[TAM];
	  genera_alea(mivector,TAM);
	  cout<<"Vector inicial" << endl;
	  muestra(mivector,TAM);
	  ordena(mivector,TAM);
	  cout<<"Vector ordenado" << endl;
	  muestra(mivector,TAM); 
	        
	  system("pause");
	return 0;
} 

void genera_alea(int datos[], int n) 
{
  // inicialización del generador aleatorio
  //srand(time(NULL));
  srand (getpid());
  // generación de n números entre 1 y 1000 
  for(int i=0;i<n;i++) 	datos[i]=rand()%1000+1;
}
void muestra(int datos[], int n)
{
  for(int i=0;i<n;i++) 
     cout<<datos[i] << " ";
  cout<<endl;
}
void intercambia(int &a, int &b) 
{
   int tmp=a;
   a=b;
   b=tmp;
}  
void ordena(int datos[], int n)
{
// parte ordenada=0..indice-1
  for (int indice=0; indice<n-1; indice++) 
	{ 
	    /*para cada resto buscamos el elemento menor*/
	    int menor=1001;
	    int posicion=0; 
	    for (int i=indice; i<n; i++)  
	      if (datos[i]<menor) 
		  {
	        menor=datos[i];    
	        posicion=i;
	      }
	    /*intercambiamos el menor con la primera posicion del resto*/
	  	intercambia(datos[indice],datos[posicion]);
	}     
}

