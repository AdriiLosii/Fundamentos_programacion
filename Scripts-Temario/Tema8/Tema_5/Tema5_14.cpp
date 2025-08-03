#include<iostream>
using namespace std;
const int fil=10;
const int col=10;
int main()
{
//a, b, cc son matrices
  double a[fil][col],b[fil][col];
  double cc[fil][col];
/*i j para los for, f y c para definir las fil y col que se van a usar*/
  int i,j,f,c;
/*se pide f asegurando que no sea mayor que fil*/
  cout<<"Cuantas filas vas a usar? ";
  do{
    cin>>f;
  }while(f>fil);
/*se pide c asegurando que no sea mayor que col*/
  cout<<"Cuantas columnas vas a usar? ";
  do{
    cin>>c;
  }while(c>col);
 //pedir la primera matriz
  for (i=0;i<f;i++)
    for (j=0;j<c;j++)
	{
	    cout<<"Elemento [" << i << "][" << j<< "] " ;
	    cin>>a[i][j];
  	}
  //pedir la segunda matriz
  for (i=0;i<f;i++)
    for (j=0;j<c;j++)
	{
	    cout<<"Elemento [" << i << "][" << j<< "] " ;
	    cin>>b[i][j];
  	}
  //calcular la suma de a y b
  for (i=0;i<f;i++)
    for (j=0;j<c;j++)
      cc[i][j]=a[i][j]+b[i][j];
  //mostrar el resultado
  for (i=0;i<f;i++)
  {
    for (j=0;j<c;j++)
      cout<<cc[i][j]<<"\t";
    cout<<endl;
  }
  return 0;
}

