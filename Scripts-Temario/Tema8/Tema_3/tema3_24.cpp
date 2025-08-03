#include <iostream>
using namespace std;
int main()
{
	int x,n,i;
	int par=0, impar=0;
	do
	{
		cout<<"Solicito dos numeros x<n "<<endl;
		cout<<"Dame x: "<<endl;
		cin>>x;
		cout<<"Dame n: "<<endl;
		cin>>n;
	} while (x>n);
	for(i=x; i<=n; i++ )
		if ((i%2)==0) par+=i;
		else impar+=i;
	cout<<"El resultado suma par: "<<par<<" e impar: "<<impar<<endl;
	system("PAUSE");
	return 0;
}

