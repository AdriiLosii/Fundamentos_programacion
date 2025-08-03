#include <iostream>
using namespace std;

int main () {
    // Declaración de variables
    int tmp, b, c;
  // Lectura de datos
    cout<< "Introduzca valor para tmp --> ";
    cin >> tmp;    

    cout<<endl<< "Introduzca valor para b --> ";
    cin >> b;    
    
    cout<<endl<< "Introduzca valor para c --> ";
    cin >> c;    
    
    // Estructura condicional
    if (tmp < b)
       c=c+1;  // Equivalente a c++

    // Visualización de resultados
    cout <<endl<< "Los valores finales son tmp--> "<< tmp 
         << ", b --> " << b 
         << " y c --> " << c << endl;
    
    system("pause");
    return 0;
}

