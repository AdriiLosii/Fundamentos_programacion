#include <iostream>
using namespace std;
int vuelta(int);
//int vuelta(int);
int main()
{
  int n;
  char resp;
  do{
   cout<<"Dame el numero: ";
   cin>>n;
   cout<<"El numero es: "<<n<<" y dado la vuelta "<<vuelta(n)<<endl;
   cout<<"Repetimos S/N: ";
   cin >>resp; 
   }while(resp=='S'||resp=='s');
system("PAUSE");
return 0;
}
int vuelta(int n)
{   
    static int v=0;
    v=v*10+n%10;
    if(n>10) vuelta(n/10);
    return v;
}

