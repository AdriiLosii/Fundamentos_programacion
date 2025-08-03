#include <iostream>
using namespace std; 
void transferir( int n, char desde, char hacia, char temp); 
int main() 
{ 
int n; 
cout<<"Bienvenido a las torres de Hanoi "<<endl; 
cout<<"¿Cuántos discos?"<<endl; 
cin>>n; 
transferir(n,'I','D','C');
system ("pause");
return 0; 
} 

void transferir(int n, char desde, char hacia, char temp) 
{ 
/* transferir n discos de un pivote a otro*/ 
/* n = numero de discos 
desde = origen 
hacia = destino 
temp = temporal */ 
if (n>0) 
{ 
transferir (n-1, desde, temp, hacia); 
cout<<"mover disco "<<desde<<" hasta "<<hacia<<endl; 
transferir (n-1, temp, hacia,desde); 
} 
return;
} 

