#include<iostream>
using namespace std;
#define fil 10
#define col 25
void suma(double a[][col],double b[][col],
double cc[][col],int ,int );
void lee(double x[][col],int, int);
void muestra(double x[][col],int,int);

int main()
{
	int f,c;
	double x[fil][col],y[fil][col],z[fil][col];
	cout<<"Introduce filas y columnas:";
	do{
		cin>>f;
	}while(f>fil);
	
	do{
		cin>>c;
	}while(c>col);
	lee(x,f,c);
	lee(y,f,c);
	suma(x,y,z,f,c);
	muestra(z,f,c);
	system ("pause");
	return 0;
}
//suma a y b devuelve el resultado en cc
void suma(double a[][col],double b[][col],double cc[][col],int f,int c)
{
	for (int i=0;i<f;i++)
	  for (int j=0;j<c;j++)
		cc[i][j]=a[i][j]+b[i][j];
}
//pide una matriz por el teclado
void lee(double x[][col],int f,int c)
{
for (int i=0;i<f;i++)
  for (int j=0;j<c;j++)
	{
		cout<<"Elemento [" << i << "][" << j<< "] " ;
		cin>>x[i][j];
	}
}
//muestra una matriz por la pantalla
void muestra(double x[][col],int f,int c)
{
	for (int i=0;i<f;i++)
	{
	for (int j=0;j<c;j++)
		cout<<x[i][j] << " ";
	cout<<endl;
	}
}

