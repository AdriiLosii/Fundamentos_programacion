#include <iostream>
#define Max_tam 20
using namespace std;
void leer_vector (int v[],int);
int max_vector (int v[],int,int &);
void mostrar_vector (int v[],int);
int main () 
{
    int tam,posicion;
    int vector[Max_tam];
    cout<<"Dame el tamanyo del vector: ";
    cin>>tam;
    leer_vector (vector,tam);
    cout<<"El maximo del vector: ";
    mostrar_vector(vector,tam);
    cout<<" es: " << max_vector(vector,tam,posicion);
    cout<<" en la posicion: "<<posicion<<endl;
    system("pause");
    return 0;
} // fin de main
// Devuelve un vector con los numeros dados
void leer_vector (int v[],int t) 
{
    for (int i=0;i<t;i++) 
	{
        cout<<"v[" << i << "]: ";
        cin>>v[i];
    }
} // fin de leer_vector
// Devuelve el mayor valor del vector dado
int max_vector (int v[], int t, int &p) 
{
    int max=v[0];
    p=0;
    for (int i=1;i<t;i++)
        if (v[i]>max) 
		{
            p=i;
            max=v[i];
        }
    return max;
}
// Muestra el contenido del vector dado
void mostrar_vector (int v[], int t) 
{
    // Escribe los elementos del vector entre [] y separados por “,”
    cout<<"[";
    for (int i=0;i<t;i++) 
	{
        cout<<v[i];
        if (i<t-1) cout<<",";
    }
    cout<<"]";
} // fin de mostrar_vector

