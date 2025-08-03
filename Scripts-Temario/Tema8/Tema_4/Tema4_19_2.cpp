#include <iostream>
using namespace std;
void vuelta(int,int&);
//int vuelta(int);
int main()
{
   int n;
   char resp;
   do{
     cout<<"Dame el numero:";
     cin>>n;
     int v=0;
     vuelta(n,v);
     cout<<"El numero es: "<<n<<" y dado la vuelta "<<v<<endl;
     cout<<"Repetimos S/N:";
     cin >>resp;    
	 }while(resp=='S'||resp=='s');
system("PAUSE");
return 0;
}
void vuelta(int n, int &v)
{
    v=v*10+n%10;
    if(n>=10) vuelta(n/10,v);
}

