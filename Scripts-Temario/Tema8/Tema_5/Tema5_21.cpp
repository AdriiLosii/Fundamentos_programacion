#include <iostream>
using namespace std;
enum semaforo {rojo,amarillo,verde} est; 
int main() 
{ 
   int estado=(semaforo)est; 
    for(estado;estado<=verde;estado++)
        switch(estado) 
        { 
            case rojo: 
                cout<<"Parar, sino multa" <<endl; 
                break; 
            case amarillo: 
                cout<<"Parar si no tienes vehículo encima" <<endl; 
                break; 
            case verde: 
                cout<<"Circular" <<endl; 
                break; 
        }
    system("pause");
    return 1;
}

