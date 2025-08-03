#include <iostream>
#include <vector>
#define Max_tam 20
using namespace std;
void leer_vector (int v[],int);
int max_vector (int v[],int);
int main () 
{   
    int tam;
    int vector[Max_tam];
    
    cout<<"Dame el tamanyo del vector: ";
    cin>>tam;
    leer_vector (vector,tam);
    
    cout<<"El maximo del vector es: " << max_vector (vector,tam) << endl;
   return 0;   
} // fin de main
/*Devuelve un vector con los numeros dados*/
void leer_vector (int v[], int t) {
    int i;
/*Pide cada numero y lo mete en el vector*/
    for (i=0;i<t;i++) 
	{
        cout<<"v[" << i << "]: ";
        cin>>v[i];
    }
} // fin de leer_vector
/*Devuelve el mayor valor del vector dado*/
int max_vector (int v[], int t) 
{
    int i, max=v[0];
    
    for (i=1;i<t;i++)
        if (v[i]>max)
            max=v[i];
    return max;
} // fin de max_vector

