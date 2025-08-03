#include <iostream> 
using namespace std;
unsigned int vuelta(unsigned int);
int main()
{
    unsigned int n;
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
unsigned int vuelta(unsigned int n)
{   
	unsigned int v=0;
	while (n>0)
	{
	    v=v*10+n%10;
		n=n/10;
	}
	return v;
}

