#include <iostream>
#include <cstring>
using namespace std;
int main()
{
  string mensaje;  //declara un objeto string
  cout<<"Introduzca una cadena:\n";
  getline(cin, mensaje);
  cout<<"La cadena que se acaba de introducir es:\n" << mensaje << endl;
  system("pause");
  return 0;
}

