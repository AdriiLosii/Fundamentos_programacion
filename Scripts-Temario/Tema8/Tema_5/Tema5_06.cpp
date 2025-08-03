#include<iostream>
using namespace std;
#define TAM 10
//suma a y b devuelve el resultado en c
void suma(double a[],double b[],double c[],int);
//pide un vector por el teclado
void lee_vector(double x[],int);
//muestra un vector por la pantalla
void muest_vector(double x[],int);
//multiplica el vector por un escalar
void mult_x_escalar(double x[],int,double);
int main()
{   int n; 
    double x[TAM],y[TAM],z[TAM];
    cout<< "Cuantos elementos vas a usar? ";
    do{ 
		cin>>n;
    }while(n>TAM);
    lee_vector(x,n);
    lee_vector(y,n);
    suma(x,y,z,n);
    muest_vector(z,n);
    cout<<"leo el escalar y lo multiplico por el vector ";
    double escalar;
    cin>>escalar;
    mult_x_escalar(x,n,escalar);
    cout<<"resultado"<<endl;
    muest_vector(x,n);
    system("pause");
    return 0;
}
void suma(double a[],double b[],double c[],int n) 
{ 
int i;
  for (i=0;i<n;i++) 
     c[i]=a[i]+b[i];
}
void lee_vector(double x[],int n) 
{ 
int i;
  for (i=0;i<n;i++)
  {   cout<< "dame valor "<<i<<" del vector ";
      cin>>x[i];
      cout<<endl;
  }
}
void muest_vector(double x[],int n) 
{ 
int i;
  for (i=0;i<n;i++) 
      cout<<"elemento "<<i<<" es "<<x[i]<<endl;
}
void mult_x_escalar(double x[],int n,double y)
{  
int i;
   for (i=0;i<n;i++) 
     x[i]=x[i]*y;
}

