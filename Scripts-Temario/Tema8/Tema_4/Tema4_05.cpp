#include <iostream>
using namespace std;
int maximo (int,int);
int main() 
{
	int x,y,max;
	x=2;y=4; 
	max = maximo(x,y*2);
	cout<<max<<endl;
	system("pause"); 
	return 0;
}
int maximo(int a,int b) 
{
	int max;
	if ( a>b ) max=a;
	else max = b;
	return max;
} 

