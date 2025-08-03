#include<iostream>
#include<cmath>
using namespace std;
double Media ( double, double, double & ); //prototipo 
//Necesita: dos valores reales y una variable real por referencia
//Modifica: el tercer parámetro, asignándole la diferencia
//          respecto a la media de los valores
//Devuelve: la media de los dos valores reales
int main() 
{
	double a,b,distancia;
	cout<<"Dame dos valores reales";   
	cin>>a>>b;
	double media=Media(a,b,distancia);
	cout<<"La media es : "<<media<<endl;
	cout<<"Diferencia con la media: "<<distancia<<endl;	
	return 0;
}
double Media ( double x, double y, double &dif ) 
{
	double m=(x+y)/2; //en m tenemos la media
	dif = fabs(x-m); //calculamos la diferencia en valor absoluto
	return m;
}

