#include <iostream>
using namespace std; 
struct fecha 
{ 
	int dia; 
	int mes; 
	int anno; 
}; 
struct fecha leer_fecha(void); 
void imprimir_fecha(struct fecha f);
int main() 
{ 
	struct fecha fecha_de_hoy; 
	fecha_de_hoy=leer_fecha(); imprimir_fecha(fecha_de_hoy); return 0;
}
void imprimir_fecha(struct fecha f) 
{ 
	cout<<"Dia: "<<f.dia<<endl; 
	cout<<"Mes: "<<f.mes<<endl; 
	cout<<"Anno: "<<f.anno; 
	return; 
}
struct fecha leer_fecha(void) 
{ 
	struct fecha f; 
	cout<<"Dia: "<<endl; 
	cin>>f.dia; 
	cout<<"Mes: "<<endl; 
	cin>>f.mes; 
	cout<<"Anno: "<<endl; 
	cin>>f.anno; 
	return(f); 
} 

