#include <iostream>
using namespace std;
struct punto
{
	double x;
	double y;
};

void leer_punto(struct punto &p); 
void imprimir_punto(struct punto p);	
int main()
{	
	struct punto p1;
	/*Pasamos el punto por referencia a la función leer_punto()*/
	leer_punto(p1);
	imprimir_punto(p1);
	system ("pause");
	return 0;
}

void leer_punto(struct punto &p)
{
	cout<<"x="; 
	cin>>p.x; 
	cout<<"y="; 
	cin>>p.y; 
}

void imprimir_punto(struct punto p)
{
	cout<<"x="<<p.x;
	cout<<"y="<<p.y;
}

