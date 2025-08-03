#include <iostream>
using namespace std;
void swap_ref (int &a,int &b);//void swap_ref(int&,int&); 
main() 
{ 
	int x = 2;int y = 5; 
	cout<<"Antes x = "<<x<<", y = "<< y<<endl; 
	swap_ref(x, y); 
	cout<<"Despues x = "<<x<<", y = "<< y<<endl; 
	system ("pause");
	return 0;
}
void swap_ref (int &a, int &b) 
{ 
	int temp; 
	temp = b; 
	b = a; 
	a = temp; 
} 

