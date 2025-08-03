#include<iostream>
using namespace std;
const int TAM=10;
int main()
{
	double a[TAM],b[TAM],c[TAM]; 
	int i,n;
	/*a, b, c son vectores. i para el for, n para definir cuantos de TAM se van a usar. Se pide n asegurando que no sea mayor que TAM*/
	do{
		cout << "Cuantos elementos vas a usar? ";
		cin >> n;
	  }while(n>TAM);
	/*pedir del primer vector sólo los elementos que se van a usar*/
	for (i=0;i<n;i++) 
	  {
	//se informa del elemento que se pide
		cout << "Introduce elemento a[" << i<<"] ";
	//se pide el elemento i-esimo
		cin >> a[i];
	  }
	/*pedir del segundo vector sólo los elementos que se van a usar*/
	for (i=0;i<n;i++) 
	  {
		cout << "Introduce elemento b[" << i<<"] ";
		cin >> b[i];
	  }
	/*calcular la suma de a y b. Cada elemento de c es la suma de los elementos correspondientes. Sólo se utilizan los elementos que se han pedido*/
	for (i=0;i<n;i++)
			c[i]=a[i]+b[i];
	  cout<<"mostrar el resultado en una sola línea, sólo los elementos calculados\n";
	for (i=0;i<n;i++) 
		cout << c[i] << " ";
		cout<<endl;
	  cout<<"mostrar el resultado indicando el índice, un valor en cada línea\n";
	for (i=0;i<n;i++)
		cout << i << " " << c[i] << endl;
	  system("pause");  
	  return 0;
}

