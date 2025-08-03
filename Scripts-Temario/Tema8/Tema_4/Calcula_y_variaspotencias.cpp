#include <iostream>
using namespace std;
int Calcula( int, int & );
void VariasPotencias(int, int &, int & );
int main() {
   int x = 2, y, z;
   z = Calcula(x,y);
   cout<<"x= "<<x<<" y= "<<y<<" z= "<<z<<endl;
   z = Calcula(3,y);
   cout<<"x= "<<x<<" y= "<<y<<" z= "<<z<<endl;
   y=4;
   z = Calcula(x,y); 
   cout<<"x= "<<x<<" y= "<<y<<" z= "<<z<<endl;
   VariasPotencias(x,y,z);
    cout<<"x= "<<x<<" y= "<<y<<" z= "<<z<<endl;
   VariasPotencias(3,x,x);
    cout<<"x= "<<x<<" y= "<<y<<" z= "<<z<<endl;
    system("pause");
    return 0;
}
int Calcula( int numero, int &numero_3 ){
   numero_3 = numero * numero * numero;
   return numero = numero * numero;	
}
void VariasPotencias(int entero, int &cuadrado, int &cubo ){
   cuadrado = entero * entero;
   cubo = cuadrado * entero;       
}

