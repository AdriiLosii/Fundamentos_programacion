#include <iostream>
using namespace std;
int main()
{
	int n;
	double x,potencia=1;
	cout<<"Dame x: "<<endl;
	cin>>x;
	do{
		cout<<"Dame n, con n>0: "<<endl;
		cin>>n;
	}while (n<=0);
	for (int i=0; i<n ; i++)
		potencia=potencia * x;
	cout<<"El resultado es:" <<potencia<<endl;
	system("PAUSE");
	return 0;
}

